# RL-AMCL Controller (ROS 2)

This is a simple ROS 2 node that enhances Adaptive Monte Carlo Localization (AMCL) using a reinforcement learning-inspired approach. The node observes pose errors between AMCL estimates and corrected ground truth (e.g., from PL-ICP), and dynamically adjusts motion noise parameters (alpha1–alpha6) to improve localization accuracy.

## Features

- Subscribes to AMCL and corrected pose topics
- Computes pose error in real-time
- Dynamically adjusts AMCL parameters using a simple heuristic
- Modular structure for future RL agent integration

## Requirements

- ROS 2 (tested with Humble or later)
- Python 3.8+
- `rclpy`, `geometry_msgs`, `rcl_interfaces`, `std_srvs`, `numpy`

## Installation

1. Clone or copy the repository into your ROS 2 workspace:
   ```bash
   cd ~/ros2_ws/src
   git clone <this-repo> rl_amcl_controller
   cd ~/ros2_ws
   colcon build
   ```

2. Source your workspace:
   ```bash
   source install/setup.bash
   ```

## Running the Node

Make sure AMCL is running and publishing `/amcl_pose`. Also, ensure `/corrected_pose` is being published (e.g., from PL-ICP or `/gazebo/model_states` as ground truth).

Run the controller:
```bash
ros2 run rl_amcl_controller rl_controller_node
```

## Notes

- The RL logic is currently a placeholder heuristic based on pose error magnitude.
- You can replace the logic in `run_rl_policy()` with any learning algorithm.
- Ensure `/amcl/set_parameters` service is available to allow dynamic parameter updates.
