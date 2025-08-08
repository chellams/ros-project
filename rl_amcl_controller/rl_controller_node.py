import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseWithCovarianceStamped
from std_srvs.srv import Empty
from rcl_interfaces.srv import SetParameters
from rcl_interfaces.msg import Parameter, ParameterValue, ParameterType

import numpy as np

class RLAMCLController(Node):
    def __init__(self):
        super().__init__('rl_amcl_controller')

        # Subscribers
        self.subscription_amcl = self.create_subscription(
            PoseWithCovarianceStamped,
            '/amcl_pose',
            self.amcl_callback,
            10
        )
        self.subscription_gt = self.create_subscription(
            PoseWithCovarianceStamped,
            '/corrected_pose',
            self.corrected_callback,
            10
        )

        # State holders
        self.amcl_pose = None
        self.corrected_pose = None

        # Timer to run RL update logic
        self.timer = self.create_timer(1.0, self.run_rl_policy)

        self.get_logger().info("RL-AMCL Controller Node started.")

    def amcl_callback(self, msg):
        self.amcl_pose = msg.pose.pose

    def corrected_callback(self, msg):
        self.corrected_pose = msg.pose.pose

    def compute_pose_error(self):
        if self.amcl_pose is None or self.corrected_pose is None:
            return None

        dx = self.corrected_pose.position.x - self.amcl_pose.position.x
        dy = self.corrected_pose.position.y - self.amcl_pose.position.y

        # Basic Euclidean distance as pose error
        pose_error = np.sqrt(dx**2 + dy**2)
        return pose_error

    def run_rl_policy(self):
        pose_error = self.compute_pose_error()
        if pose_error is None:
            return

        # === Simple heuristic policy ===
        if pose_error > 0.5:
            alpha = 0.8
        elif pose_error > 0.2:
            alpha = 0.4
        else:
            alpha = 0.1

        # Set all alphas to same for simplicity
        alpha_params = {
            'alpha1': alpha,
            'alpha2': alpha,
            'alpha3': alpha,
            'alpha4': alpha,
            'alpha5': alpha,
            'alpha6': alpha
        }

        # Update parameters
        self.set_amcl_params(alpha_params)

    def set_amcl_params(self, params_dict):
        client = self.create_client(SetParameters, '/amcl/set_parameters')
        while not client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn('Waiting for /amcl/set_parameters service...')

        req = SetParameters.Request()
        for k, v in params_dict.items():
            p = Parameter()
            p.name = k
            p.value = ParameterValue(type=ParameterType.PARAMETER_DOUBLE, double_value=v)
            req.parameters.append(p)

        future = client.call_async(req)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            self.get_logger().info(f"Updated AMCL params: {params_dict}")
        else:
            self.get_logger().error("Failed to set AMCL parameters.")

def main(args=None):
    rclpy.init(args=args)
    node = RLAMCLController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
