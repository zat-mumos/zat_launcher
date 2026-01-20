from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, SetEnvironmentVariable, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from pathlib import Path

import os
import subprocess


def launch_setup(context, SECURE_NODES, **kargs):
    # =======================================================
    # Make sure the keystore path is set and exists

    node_keystore = LaunchConfiguration("node_keystore").perform(context)
    absolute_path = Path(node_keystore).expanduser()

    absolute_path.mkdir(parents=True, exist_ok=True)
    print("Keystore path for the nodes already exists")
        
    # ===================================================
    # The following section emulates the command:
    # ros2 security create_keystore <keystore_path>
    # to get public and private keystore

    keystore = LaunchConfiguration("keystore").perform(context)
    keystore = Path(keystore)
    children = Path(keystore, "private")

    if not children.exists():
        subprocess.run([
            "ros2", "security", "create_keystore",
            str(keystore)
        ])
        print(f"Your public and private keys are now set in {keystore} directory")

    else:
        print("Skipping keystore creation")


    security_value = LaunchConfiguration('security').perform(context).lower().strip()
    if security_value not in ['true', 'false']:
        raise RuntimeError(f"Invalid security value: '{security_value}', type 'true' or 'false'")
    
    list_of_actions = []

    # Set global security environment

    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_DOMAIN_ID',
        value='0')) # This value can be change as long as is changed in the "security_setup.sh file too"
    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_SECURITY_KEYSTORE',
        value=str(keystore)))
    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_SECURITY_ENABLE',
        value=security_value))
    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_SECURITY_STRATEGY',
        value='Enforce'))


    for secure_node in SECURE_NODES:
        # ===================================================
        # The following "ExtecuteProcess" section emulates the command:
        # ros2 security create_enclave <keystore_path> <node_registration>
        # used to get each node enclave files

        package = secure_node.node_package
        executable = secure_node.node_executable
        node_registration = f"/{package}/{executable}"

        enclave_path = Path(keystore, "enclaves", node_registration)

        if enclave_path.exists():
            print(f"Skipping enclave for {node_registration}...")
        else:
            enclave_cmd = f"ros2 security create_enclave {keystore} {node_registration}"

            list_of_actions.append(
                ExecuteProcess(
                    cmd=[enclave_cmd],
                    cwd=str(absolute_path.parent),
                    shell=True
                )
            )
            print(f"Enclave for {node_registration} is set")

    return list_of_actions



def generate_launch_description():

    package_name = 'esense_pkg'

    # Wearable sensor arguments
    esense_endpoint_arg = DeclareLaunchArgument(
        'esense_endpoint',
        default_value='esense/data',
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
        default_value='/sensor/esense/data',
        description='Sample no and data from esense sensors'
    )

    esense_sensor_timer = DeclareLaunchArgument(
        'esense_timer',
        default_value='1.0',
        description='ROS node timer'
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

    rosbag_recording_external_dir_arg = DeclareLaunchArgument(
        'rosbag_recording_external_dir',
        default_value='/media/zat/sn-backup-1',
        description='Directory in which the rosbag recordings will be stored'
    )

    rosbag_recording_local_dir_arg = DeclareLaunchArgument(
        'rosbag_recording_local_dir',
        default_value='~/zat_recordings',
        description='Directory in which the rosbag recordings will be stored'
    )


    # zat synch consore related arguments
    movella_topic_arg = DeclareLaunchArgument(
        'movella_topic',
        default_value='/sensor/movella/imu_data',
        description='Topic in which movella data is published'
    )

    esense_topic_arg = DeclareLaunchArgument(
        'esense_topic',
        default_value='/sensor/esense/data',
        description='Topic in which essense data is published'
    )

    emotibit_accelerometer_topic_arg = DeclareLaunchArgument(
        'emotibit_accelerometer_topic',
        default_value='/emotibit/acc',
        description='Topic in which emotibit accelerometer data is published'
    )

    emotibit_gyroscope_topic_arg = DeclareLaunchArgument(
        'emotibit_gyroscope_topic',
        default_value='/emotibit/gyro',
        description='Topic in which emotibit gyroscope data is published'
    )

    emotibit_magnetometer_topic_arg = DeclareLaunchArgument(
        'emotibit_magnetometer_topic',
        default_value='/emotibit/mag',
        description='Topic in which emotibit magnetometer data is published'
    )

    emotibit_ppg_topic_arg = DeclareLaunchArgument(
        'emotibit_ppg_topic',
        default_value='/emotibit/ppg',
        description='Topic in which emotibit ppg data is published'
    )

    emotibit_eda_topic_arg = DeclareLaunchArgument(
        'emotibit_eda_topic',
        default_value='/emotibit/eda',
        description='Topic in which emotibit eda data is published'
    )

    emotibit_temperature_topic_arg = DeclareLaunchArgument(
        'emotibit_temperature_topic',
        default_value='/emotibit/temp',
        description='Topic in which emotibit temperature data is published'
    )

    emotibit_synch_topic_arg = DeclareLaunchArgument(
        'emotibit_synch_topic',
        default_value='/sensor/emotibit/data',
        description='Topic in which emotibit synch data is published'
    )

    consor_wearable_sensor_topic_arg = DeclareLaunchArgument(
        'consor_wearable_sensor_topic',
        default_value='/sensor/consor/wearable/data',
        description='Topic in which consor wearable sensor data is published'
    )

    sync_topic_arg = DeclareLaunchArgument(
        'sync_topic',
        default_value='/sensor/synched/data',
        description='Topic in which sycned sensor data is published'
    )

    movella_buffer_duration_arg = DeclareLaunchArgument(
        'buffer_duration',
        default_value='3000',
        description="Buffer duration for data collection in milliseconds"
    ) 

    movella_output_rate_arg = DeclareLaunchArgument(
        'output_rate',
        default_value='1',
        description="Output rate for publishing data (Hz)"
    )

    # SROS keystore
    dec_keystore = DeclareLaunchArgument(
            name="keystore",
            default_value="keystore",
            description="Path to the folder that contains user secure keys"
        )

    node_keystore = DeclareLaunchArgument(
            name="node_keystore",
            default_value="keystore",
            description="Path to the keystore used by secure nodes"
        )


    # Nodes
    proxy_node = Node(
        package='zat_proxy',
        executable='python_proxy',
        name='proxy',
        output='screen',
        parameters=[{
            'server_ip': LaunchConfiguration('server_ip'),
            'pub_http_period': LaunchConfiguration('pub_http_period'),
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_endpoint': LaunchConfiguration('esense_endpoint'),
        }],
        arguments=['--ros-args', '--enclave', "/zat_proxy/python_proxy"],
    )

    #esense node
    physiosensor_node = Node(
        package='esense_pkg',
        executable='publish_esense_data_via_lsl',
        name='esense_physiological_sensors',
        output='screen',
        parameters=[{
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_timer': LaunchConfiguration('esense_timer')
        }],
        arguments=['--ros-args', '--enclave',"/esense_pkg/publish_esense_data_via_lsl"],
    )


    # Movella node
    movella_node = Node(
        package='movella_pkg',
        executable='imu_batch_node',  # must match entry in setup.py
        name='movella_dot_node',
        output='screen',
        parameters=[{
            'output_rate': LaunchConfiguration('imu_output_rate'),
            'imu_topic': LaunchConfiguration('imu_topic'),
            'buffer_duration': LaunchConfiguration('imu_buffer_duration')
        }],
        arguments=['--ros-args', '--enclave', "/movella_pkg/imu_batch_node"],
    )

    #emotibit node
    emotibit_node = Node(
        package='emotibit_sdk',
        executable='publish_emotibit_data_with_sdk',
        name='sensor_data_emotibit_with_sdk',
        output='screen',
        parameters=[os.path.join(get_package_share_directory('emotibit_sdk'), 'config', 'emotibit_params.yaml')]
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
            'rosbag_recording_external_dir': LaunchConfiguration('rosbag_recording_external_dir'),
            'rosbag_recording_local_dir': LaunchConfiguration('rosbag_recording_local_dir')
        }]
    )


    # consor synch  node
    consor_sync_node = Node(
        package='zat_consor_sync',
        executable='zat_consor',
        name='zat_consor',
        output='screen',
        parameters=[{
            'movella_topic' : LaunchConfiguration('movella_topic'),
            'esense_topic' : LaunchConfiguration('esense_topic'),
            'emotibit_accelerometer_topic' : LaunchConfiguration('emotibit_accelerometer_topic'),
            'emotibit_gyroscope_topic' : LaunchConfiguration('emotibit_gyroscope_topic'),
            'emotibit_magnetometer_topic' : LaunchConfiguration('emotibit_magnetometer_topic'),
            'emotibit_ppg_topic' : LaunchConfiguration('emotibit_ppg_topic'),
            'emotibit_eda_topic' : LaunchConfiguration('emotibit_eda_topic'),
            'emotibit_temperature_topic' : LaunchConfiguration('emotibit_temperature_topic'),
            'emotibit_synch_topic' : LaunchConfiguration('emotibit_synch_topic'),
            'consor_wearable_sensor_topic' :LaunchConfiguration('consor_wearable_sensor_topic'),
            'sync_topic' : LaunchConfiguration('sync_topic')
        }]
    )

    # movella node
    movella_node = Node(
        package='movella_pkg',
        executable='imu_batch_node',
        name='movella_dot_node',
        output='screen',
        parameters=[{
            'output_rate' : LaunchConfiguration('output_rate'),
            'buffer_duration' : LaunchConfiguration('buffer_duration'),
            'imu_topic' : LaunchConfiguration('movella_topic')
        }]
    )
    # Security switch and nodes
    security_arg = DeclareLaunchArgument(
        'security',
        default_value='false',
        description='Switch security ON/OFF'
    )

    SECURE_NODES = [
            physiosensor_node,
            movella_node,
            consor_sync_node,
            # Node(
            #     package='emotibit_sdk',
            #     executable='publish_emotibit_data_with_sdk',
            # ),
        ] 
    




    return LaunchDescription([
        security_arg,

        # Wearable sensor arguments
        server_ip_arg,
        pub_http_period_arg,
        esense_sensor_arg,
        esense_endpoint_arg,
        esense_sensor_timer,

        # Saver arguments
        saver_pub_period_arg,
        saver_out_topic_arg,
        selected_topics_topic_arg,
        available_topics_topic_arg,
        recording_status_topic_arg,
        rosbag_recording_external_dir_arg,
        rosbag_recording_local_dir_arg,

        #consor synch arguments
        movella_topic_arg,
        esense_topic_arg,
        emotibit_accelerometer_topic_arg,
        emotibit_gyroscope_topic_arg,
        emotibit_magnetometer_topic_arg,
        emotibit_ppg_topic_arg,
        emotibit_eda_topic_arg,
        emotibit_temperature_topic_arg,
        emotibit_synch_topic_arg,
        consor_wearable_sensor_topic_arg,
        sync_topic_arg,

        #movella arguments
        movella_buffer_duration_arg,
        movella_output_rate_arg,
        #keystore

        dec_keystore,
        node_keystore,

        OpaqueFunction(function=launch_setup, args=[SECURE_NODES]),

        # Nodes
        proxy_node,
        physiosensor_node,
        movella_node,
        saver_node,
        consor_sync_node,
        emotibit_node,
        movella_node
    ])