from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import os


def generate_launch_description():
    package_name = 'physio_sensor'

    # Wearable sensor arguments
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

    # Saver-related arguments
    saver_pub_period_arg = DeclareLaunchArgument(
        'saver_pub_period',
        default_value='4.0',
        description='Period of published messages for saver'
    )

    saver_out_topic_arg = DeclareLaunchArgument(
        'saver_out_topic',
        default_value='/saver/status',
        description='Topic with the status of saver.'
    )

    selected_topics_topic_arg = DeclareLaunchArgument(
        'selected_topics_topic',
        default_value='/saver/selected_topics',
        description='Topic to configure data_saver topics for recording'
    )

    available_topics_topic_arg = DeclareLaunchArgument(
        'available_topics_topic',
        default_value='/saver/available_topics',
        description='Topic to publish available topics list'
    )

    recording_status_topic_arg = DeclareLaunchArgument(
        'recording_status_topic',
        default_value='/saver/event_in',
        description='Topic with the recording status for the saver node'
    )

    rosbag_recording_dir_arg = DeclareLaunchArgument(
        'rosbag_recording_dir',
        default_value='~/zat_recordings',
        description='Directory in which the rosbag recordings will be stored'
    )

    # Nodes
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

    # Saver node
    saver_node = Node(
        package='zat_saver',
        executable='saver',
        name='saver',
        output='screen',
        parameters=[{
            'pub_period': LaunchConfiguration('saver_pub_period'),
            'out_topic': LaunchConfiguration('saver_out_topic'),
            'selected_topics_topic': LaunchConfiguration('selected_topics_topic'),
            'available_topics_topic': LaunchConfiguration('available_topics_topic'),
            'recording_status_topic': LaunchConfiguration('recording_status_topic'),
            'rosbag_recording_dir': LaunchConfiguration('rosbag_recording_dir')
        }]
    )

    return LaunchDescription([
        # Wearable sensor arguments
        server_ip_arg,
        pub_http_period_arg,
        esense_sensor_arg,
        esense_endpoint_arg,
        esense_sensor_timer,
        esense_bash_script_path,

        # Saver arguments
        saver_pub_period_arg,
        saver_out_topic_arg,
        selected_topics_topic_arg,
        available_topics_topic_arg,
        recording_status_topic_arg,
        rosbag_recording_dir_arg,

        # Nodes
        proxy_node,
        physiosensor_node,
        saver_node
    ])