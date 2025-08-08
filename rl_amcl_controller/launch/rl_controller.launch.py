from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rl_amcl_controller',
            executable='rl_controller_node',
            name='rl_amcl_controller',
            output='screen'
        )
    ])
