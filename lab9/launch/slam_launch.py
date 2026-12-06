import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    params_file = DeclareLaunchArgument(
        'params_file',
        default_value=os.path.join(
            get_package_share_directory('lab9'),
            'params',
            'lab9_params.yaml',
        ),
    )

    lidar_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [FindPackageShare('rplidar_ros'), '/launch/rplidar_a1_launch.py']
        )
    )

    icp_odometry = Node(
        package='rtabmap_odom',
        executable='icp_odometry',
        name='icp_odometry',
        parameters=[LaunchConfiguration('params_file')],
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
        lidar_launch,
        icp_odometry,
        async_slam_toolbox,
    ])