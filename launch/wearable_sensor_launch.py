from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import os


def generate_launch_description():
    package_name = 'physio_sensor'

    esense_endpoint_arg = DeclareLaunchArgument(
        'esense_endpoint',
        default_value='esense',
        description='Sample no and data from esense sensors'
    )

    pub_http_period_arg = DeclareLaunchArgument(
        'pub_http_period',
        default_value='0.3',
        description='Period of published http requests'
    )

    server_ip_arg = DeclareLaunchArgument(
        'server_ip',
        default_value='127.0.0.1:5000',
        description='IP address of the server'
    )

    esense_sensor_arg = DeclareLaunchArgument(
        'esense_topic',
        default_value='/sensor/esense_data',
        description='Sample no and data from esense sensors'
    )

    esense_sensor_timer = DeclareLaunchArgument(
        'esense_timer',
        default_value='0.5',
        description='ROS node timer'
    )

    esense_bash_script_path = DeclareLaunchArgument(
        'esense_bash_script_path',
        default_value=os.path.join(get_package_share_directory(package_name), 'scripts', 'main.sh'),
        description='Path to main.sh bash script for esense sensors'
    )

    proxy_node = Node(
        package='zat_proxy',
        executable='python_proxy.py',
        name='proxy',
        output='screen',
        parameters=[{
            'server_ip': LaunchConfiguration('server_ip'),
            'pub_http_period': LaunchConfiguration('pub_http_period'),
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_endpoint': LaunchConfiguration('esense_endpoint'),
        }]
    )

    physiosensor_node = Node(
        package=package_name,
        executable='publish_esense_data',
        name='esense_physiological_sensors',
        output='screen',
        parameters=[{
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_timer': LaunchConfiguration('esense_timer'),
            'esense_bash_script_path': LaunchConfiguration('esense_bash_script_path')
        }]
    )

    return LaunchDescription([
        server_ip_arg,
        pub_http_period_arg,
        esense_sensor_arg,
        esense_endpoint_arg,
        esense_sensor_timer,
        esense_bash_script_path,
        proxy_node,
        physiosensor_node
    ])