import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    lab10_share = get_package_share_directory('lab10')
    params_file = DeclareLaunchArgument(
        'params_file',
        default_value=os.path.join(
            lab10_share,
            'params',
            'lab10_params.yaml',
        ),
        description='Path to ICP odometry and SLAM Toolbox parameters',
    )

    simulation_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(lab10_share, 'launch', 'simulation_launch.py')
        )
    )

    icp_odometry = Node(
        package='rtabmap_odom',
        executable='icp_odometry',
        name='icp_odometry',
        parameters=[LaunchConfiguration('params_file')],
        arguments=['--ros-args', '--log-level', 'WARN'],
        output='screen',
    )

    async_slam_toolbox = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        parameters=[LaunchConfiguration('params_file')],
        output='screen',
    )

    return LaunchDescription([
        params_file,
        simulation_launch,
        icp_odometry,
        async_slam_toolbox,
    ])
