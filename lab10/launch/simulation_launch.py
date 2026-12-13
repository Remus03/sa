import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    gazebo_ros_share = get_package_share_directory('gazebo_ros')
    lab7_share = get_package_share_directory('lab7')
    lab10_share = get_package_share_directory('lab10')

    world = os.path.join(lab7_share, 'worlds', 'turtlebot3_house.world')
    model = os.path.join(lab10_share, 'models', 'sa_car', 'model.sdf')
    gazebo_model_path = os.pathsep.join(filter(None, (
        os.path.join(lab7_share, 'models'),
        os.environ.get('GAZEBO_MODEL_PATH', ''),
    )))

    x_pose = DeclareLaunchArgument('x_pose', default_value='-2.0')
    y_pose = DeclareLaunchArgument('y_pose', default_value='0.5')

    gazebo_server = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_share, 'launch', 'gzserver.launch.py')
        ),
        launch_arguments={'world': world}.items(),
    )
    gazebo_client = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_share, 'launch', 'gzclient.launch.py')
        )
    )
    spawn_car = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'sa_car',
            '-file', model,
            '-x', LaunchConfiguration('x_pose'),
            '-y', LaunchConfiguration('y_pose'),
            '-z', '0',
        ],
        output='screen',
    )

    return LaunchDescription([
        x_pose,
        y_pose,
        SetEnvironmentVariable('GAZEBO_MODEL_PATH', gazebo_model_path),
        gazebo_server,
        gazebo_client,
        spawn_car,
    ])
