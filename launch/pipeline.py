# © 2026 Hochschule Bonn-Rhein-Sieg <https://www.h-brs.de/>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
# Public License for more details.
#
# You should have received a copy of the GNU General Public License along
# with this program. If not, see <https://www.gnu.org/licenses/>.
"""A ROS2 launch file that starts the ZAT pipeline's face/pose/emotion/engagement estimation nodes,
the eSense physiological sensor node, and the REST proxy node for camera 1.

Launch Arguments:
- camera_topic (default: '/camera/cam_1/color/image_raw')
- face_features_topic (default: 'face/features')
- pose_topic (default: 'pose/landmarks')
- emotion_topic (default: '/cam1/face/emotions')
- engagement_topic (default: '/cam1/engagement/score')
- camera_endpoint (default: 'video/cam1')
- emotion_endpoint (default: 'emotion/cam1')
- engagement_endpoint (default: 'engagement/cam1')
- esense_endpoint (default: 'esense')
- esense_topic (default: '/sensor/esense_data')
- esense_timer (default: 0.5)
- esense_bash_script_path (default: '<physio_sensor share dir>/scripts/main.sh')
- pub_period (default: 0.3)
- pub_http_period (default: 0.3)
- server_ip (default: '127.0.0.1:5000')
Nodes:
- face_feature_detector (zat_face_feature_detector, namespace: cam1): extracts facial features
  from the camera stream
- pose_estimator (zat_pose_estimator, namespace: cam1): estimates body pose from the camera stream
- emotion_recognition (zat_human_state_estimator, namespace: cam1): recognizes facial emotions
- engagement_estimator (zat_human_state_estimator, namespace: cam1): estimates the engagement
  score from face features, pose, and emotion
- proxy (zat_proxy): bridges ROS topics with the REST API server (see python_proxy.py)
- esense_physiological_sensors (physio_sensor): publishes eSense physiological sensor data
Description:
This launch file declares the topics, endpoints, and timing parameters used across the ZAT
pipeline's perception nodes for a single camera (cam1), then starts the face feature detector,
pose estimator, emotion recognizer, engagement estimator, REST proxy, and eSense sensor publisher
nodes configured with those parameters.
Author:

Michal Stolarz <michal.stolarz@h-brs.de>
Behrouz Ghamkhar <behrouz.ghamkhar@smail.inf.h-brs.de>
Swathy Satheesan <swathy.cheruvalath@smail.inf.h-brs.de>
Paola Rangel Robles <paola.rangel@smail.inf.h-brs.de>
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from launch import LaunchDescription


def generate_launch_description():
    """Build the launch description for the single-camera ZAT pipeline.

    Declares the topic, endpoint and timing arguments, then creates the face
    feature detector, pose estimator, emotion recognition, engagement estimator,
    REST proxy and eSense sensor nodes for camera 1.

    Returns:
        LaunchDescription: The launch arguments followed by all pipeline nodes.
    """
    package_name = 'esense_pkg'


    camera_topic_arg = DeclareLaunchArgument(
        'camera_topic',
        default_value='/camera/cam_1/color/image_raw',
        description='RGB image topic'
    )

    pose_camera_topic_arg = DeclareLaunchArgument(
        'pose_camera_topic',
        default_value='/cam1/pose/debug/image',
        description='RGB image topic'
    )

    face_features_topic_arg = DeclareLaunchArgument(
        'face_features_topic',
        default_value='face/features',
        description='Topic with face features'
    )

    pose_topic_arg = DeclareLaunchArgument(
        'pose_topic',
        default_value='pose/landmarks',
        description='Topic with the body pose'
    )

    emotion_topic_arg = DeclareLaunchArgument(
        'emotion_topic',
        default_value='/cam1/face/emotions',
        description='Topic with the recognized emotions'
    )

    engagement_topic_arg = DeclareLaunchArgument(
        'engagement_topic',
        default_value='/cam1/engagement/score',
        description='Topic with estimated engagement score and corresponding subscores'
    )

    game_gui_topic_arg = DeclareLaunchArgument(
        'game_gui_topic',
        default_value='/language_learning/game/gui/state',
        description='Game gui topic'
    )

    game_controller_topic_arg = DeclareLaunchArgument(
        'game_controller_topic',
        default_value='/language_learning/game/controller/state',
        description='Game controller topic'
    )

    pub_period_saver_arg = DeclareLaunchArgument(
            'pub_period_saver',
            default_value='1.0',
            description='Period of published status messages for zat_saver'
        )
    
    pub_period_game_arg = DeclareLaunchArgument(
        'pub_period_game',
        default_value='0.3',
        description='Period of published messages for the game'
    )

    camera_endpoint_arg = DeclareLaunchArgument(
        'camera_endpoint',
        default_value='video/cam1',
        description='RGB image endpoint'
    )

    emotion_endpoint_arg = DeclareLaunchArgument(
        'emotion_endpoint',
        default_value='emotion/cam1',
        description='Endpoint for the recognized emotions'
    )

    engagement_endpoint_arg = DeclareLaunchArgument(
        'engagement_endpoint',
        default_value='engagement/cam1',
        description='Endpoint for estimated engagement score and corresponding subscores'
    )

    # Wearable sensor arguments
    esense_endpoint_arg = DeclareLaunchArgument(
        'esense_endpoint',
        default_value='esense/data',
        description='Sample no and data from esense sensors'
    )

    pub_period_arg = DeclareLaunchArgument(
        'pub_period',
        default_value='0.3',
        description='Period of published messages'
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


    movella_topic_arg = DeclareLaunchArgument(
            'movella_topic',
            default_value='/sensor/movella/imu_data',
            description='Topic in which movella data is published'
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

    timer_period_topic_arg = DeclareLaunchArgument(
        'timer_period',
        default_value='0.8',
        description='The timer period for publishing combined emotibit data'
    )


    emotibit_synch_topic = DeclareLaunchArgument(
        'sync_topic',
        default_value='sensor/emotibit/data',
        description='Topic in which synched emotibit sensor data is published'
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

    # Nodes 
    face_feature_detector_node = Node(
        package='zat_face_feature_detector',
        namespace='cam1',
        executable='face_feature_detector',
        name='face_feature_detector',
        output='screen',
        parameters=[{
            'camera_topic': LaunchConfiguration('camera_topic'),
            'pub_period': LaunchConfiguration('pub_period'),
        }]
    )

    pose_estimator_node = Node(
        package='zat_pose_estimator',
        namespace='cam1',
        executable='pose_estimator',
        name='pose_estimator',
        output='screen',
        parameters=[{
            'camera_topic': LaunchConfiguration('camera_topic'),
            'pub_period': LaunchConfiguration('pub_period'),
        }]
    )

    emotion_recognition_node = Node(
        package='zat_human_state_estimator',
        executable='emotion_recognition',
        namespace='cam1',
        name='emotion_recognition',
        output='screen',
        parameters=[{
            'camera_topic': LaunchConfiguration('camera_topic'),
            'pub_period': LaunchConfiguration('pub_period'),
        }]
    )

    engagement_estimator_node = Node(
        package='zat_human_state_estimator',
        executable='engagement_estimator',
        namespace='cam1',
        name='engagement_estimator',
        output='screen',
        parameters=[{
            'face_features_topic': LaunchConfiguration('face_features_topic'),
            'pose_topic': LaunchConfiguration('pose_topic'),
            'emotion_topic': LaunchConfiguration('emotion_topic'),
            'pub_period': LaunchConfiguration('pub_period'),
        }]
    )


    language_learning_node = Node(
        package='zat_games',
        executable='language_learning',
        name='language_learning',
        output='screen',
        parameters=[{
            'in_game_topic': LaunchConfiguration('game_gui_topic'),
            'pub_period': LaunchConfiguration('pub_period_game'),
        }]
    )

    rag_node = Node(
        package='zat_rag',
        executable='rag',
        name='rag',
        output='screen',
        parameters=[{
            'in_game_controller_topic': LaunchConfiguration('game_controller_topic'),
            'in_game_gui_topic': LaunchConfiguration('game_gui_topic'),
            'pub_period': LaunchConfiguration('pub_period'),
        }]
    )

    proxy_node = Node(
        package='zat_proxy',
        executable='python_proxy',
        name='proxy',
        output='screen',
        parameters=[{
            'engagement_topic': LaunchConfiguration('engagement_topic'),
            'emotion_topic': LaunchConfiguration('emotion_topic'),
            'camera_topic': LaunchConfiguration('camera_topic'),
            'camera_endpoint': LaunchConfiguration('camera_endpoint'),
            'engagement_endpoint': LaunchConfiguration('engagement_endpoint'),
            'emotion_endpoint': LaunchConfiguration('emotion_endpoint'),
            'server_ip': LaunchConfiguration('server_ip'),
            'pub_http_period': LaunchConfiguration('pub_http_period'),
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_endpoint': LaunchConfiguration('esense_endpoint'),

        }]
    )


    #esense node
    physiosensor_node = Node(
        package=package_name,
        executable='publish_esense_data_via_lsl',
        name='esense_physiological_sensors',
        output='screen',
        parameters=[{
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_timer': LaunchConfiguration('esense_timer')
        }],
        arguments=['--ros-args', '--enclave',"/esense_pkg/publish_esense_data_via_lsl"],
    )

    #emotibit node
    emotibit_node = Node(
        package='emotibit_sdk',
        executable='publish_emotibit_data_with_sdk',
        name='sensor_data_emotibit_with_sdk',
        output='screen',
        parameters=[os.path.join(get_package_share_directory('emotibit_sdk'), 'config', 'emotibit_params.yaml')],
        arguments=['--ros-args', '--enclave', "/emotibit_sdk/publish_emotibit_data_with_sdk"],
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
        }],
        arguments=['--ros-args', '--enclave', "/zat_saver/saver"],
    )

    # combine emotibit node
    combine_emotibit_node = Node(
        package='emotibit_sdk',
        executable='combine_emotibit_modalities',
        name='combine_emotibit_modalities',
        output='screen',
        parameters=[{
            'emotibit_accelerometer_topic' : LaunchConfiguration('emotibit_accelerometer_topic'),
            'emotibit_gyroscope_topic' : LaunchConfiguration('emotibit_gyroscope_topic'),
            'emotibit_magnetometer_topic' : LaunchConfiguration('emotibit_magnetometer_topic'),
            'emotibit_ppg_topic' : LaunchConfiguration('emotibit_ppg_topic'),
            'emotibit_eda_topic' : LaunchConfiguration('emotibit_eda_topic'),
            'emotibit_temperature_topic' : LaunchConfiguration('emotibit_temperature_topic'),
            'emotibit_synch_topic' : LaunchConfiguration('emotibit_synch_topic'),
            'timer_period' : LaunchConfiguration('timer_period')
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


    return LaunchDescription([
        # camera pipeline
        camera_topic_arg,
        pub_period_arg,
        pub_period_game_arg,
        pose_camera_topic_arg,
        face_features_topic_arg,
        pose_topic_arg,
        emotion_topic_arg,
        game_gui_topic_arg,
        game_controller_topic_arg,
        pub_period_saver_arg,
        server_ip_arg,
        engagement_topic_arg,
        pub_http_period_arg,
        camera_endpoint_arg,
        emotion_endpoint_arg,
        engagement_endpoint_arg,

        # Wearable sensor arguments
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

        #combine emotibit arguments
        emotibit_accelerometer_topic_arg,
        emotibit_gyroscope_topic_arg,
        emotibit_magnetometer_topic_arg,
        emotibit_ppg_topic_arg,
        emotibit_eda_topic_arg,
        emotibit_temperature_topic_arg,
        emotibit_synch_topic_arg,
        emotibit_synch_topic,
        timer_period_topic_arg,

        #movella arguments
        movella_buffer_duration_arg,
        movella_output_rate_arg,
        movella_topic_arg,

        proxy_node,
        physiosensor_node,
        saver_node,
        combine_emotibit_node,
        emotibit_node,
        movella_node,
        face_feature_detector_node,
        pose_estimator_node,
        emotion_recognition_node,
        engagement_estimator_node,
        language_learning_node,
        rag_node
    ])