import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    params_file = DeclareLaunchArgument(
        'params_file',
        default_value=os.path.join(
            get_package_share_directory('lab9'),
            'params',
            'lab9_params.yaml',
        ),
    )

    map_yaml_file = DeclareLaunchArgument(
        'map',
        default_value='',
        description='Full path to the map YAML file',
    )

    use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='false',
    )

    odometry_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('lab9'),
                'launch',
                'odometry_launch.py',
            )
        ),
        launch_arguments={
            'params_file': LaunchConfiguration('params_file'),
        }.items(),
    )

    nav2_localization = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('nav2_bringup'),
                'launch',
                'localization_launch.py',
            )
        ),
        launch_arguments={
            'map': LaunchConfiguration('map'),
            'params_file': LaunchConfiguration('params_file'),
            'use_sim_time': LaunchConfiguration('use_sim_time'),
        }.items(),
    )

    return LaunchDescription([
        params_file,
        map_yaml_file,
        use_sim_time,
        odometry_launch,
        nav2_localization,
    ])