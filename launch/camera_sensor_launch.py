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
"""ROS2 launch file for the camera-based sensing scenario of the ZAT system.

Nodes Launched:
- face_feature_detector (zat_face_feature_detector): extracts facial features from the camera stream
- pose_estimator (zat_pose_estimator): estimates body pose landmarks from the camera stream
- emotion_recognition (zat_human_state_estimator): recognizes emotions from facial features
- engagement_estimator (zat_human_state_estimator): computes an engagement score from pose, face and emotion data
- language_learning (zat_games): runs the language-learning game logic
- rag (zat_rag): handles interaction between the game GUI and controller
- saver (zat_saver): records selected topics to rosbag files
- proxy (zat_proxy): forwards camera, emotion and engagement data to an external HTTP server
Parameters:
- camera_topic (str, default: '/camera/cam_1/color/image_raw')
- pose_camera_topic, face_features_topic, pose_topic, emotion_topic, engagement_topic
- game_gui_topic, game_controller_topic
- camera_endpoint, emotion_endpoint, engagement_endpoint
- pub_period, pub_period_saver, pub_period_game, pub_http_period
- server_ip (str, default: '127.0.0.1:5000')
- saver_pub_period, saver_out_topic, selected_topics_topic, available_topics_topic, recording_status_topic, rosbag_recording_dir
Description:
This launch file starts the full camera-based perception and interaction pipeline: it detects
face features and body pose from an RGB camera stream, estimates emotion and engagement, drives
a language-learning game, and forwards data through a proxy node to a remote server. It also
configures the data saver node for rosbag recording.
Author:
Behrouz Ghamkhar <behrouz.ghamkhar@smail.inf.h-brs.de>
Oviya Rajavel <oviya.rajavel@smail.inf.h-brs.de>
Michal Stolarz <michal.stolarz@h-brs.de>
"""

from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from launch import LaunchDescription


def generate_launch_description():
    """Build the launch description for the camera-based ZAT scenario.

    Declares all camera, game, proxy and saver launch arguments and creates the
    perception (face, pose, emotion, engagement), language-learning, RAG, saver
    and proxy nodes configured with them.

    Returns:
        LaunchDescription: The launch arguments followed by all nodes of the
        camera scenario.
    """
    # Camera-related arguments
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

    pub_period_arg = DeclareLaunchArgument(
        'pub_period',
        default_value='0.1',
        description='Period of published messages for the ML pipeline'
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

    pub_http_period_arg = DeclareLaunchArgument(
        'pub_http_period',
        default_value='0.1',
        description='Period of published http requests'
    )

    server_ip_arg = DeclareLaunchArgument(
        'server_ip',
        default_value='127.0.0.1:5000',
        description='IP address of the server'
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

    proxy_node = Node(
        package='zat_proxy',
        executable='python_proxy',
        name='proxy',
        output='screen',
        parameters=[{
            'engagement_topic': LaunchConfiguration('engagement_topic'),
            'emotion_topic': LaunchConfiguration('emotion_topic'),
            'camera_topic': LaunchConfiguration('pose_camera_topic'),
            'camera_endpoint': LaunchConfiguration('camera_endpoint'),
            'engagement_endpoint': LaunchConfiguration('engagement_endpoint'),
            'emotion_endpoint': LaunchConfiguration('emotion_endpoint'),
            'server_ip': LaunchConfiguration('server_ip'),
            'pub_http_period': LaunchConfiguration('pub_http_period'),
            'req_http_game_period': LaunchConfiguration('pub_period_game'),
        }]
    )

    return LaunchDescription([
        # Camera arguments
        camera_topic_arg,
        pose_camera_topic_arg,
        pub_period_arg,
        pub_period_game_arg,
        face_features_topic_arg,
        pose_topic_arg,
        emotion_topic_arg,
        game_gui_topic_arg,
        game_controller_topic_arg,
        saver_out_topic_arg,
        pub_period_saver_arg,
        server_ip_arg,
        engagement_topic_arg,
        pub_http_period_arg,
        camera_endpoint_arg,
        emotion_endpoint_arg,
        engagement_endpoint_arg,

        # Saver arguments
        saver_pub_period_arg,
        saver_out_topic_arg,
        selected_topics_topic_arg,
        available_topics_topic_arg,
        recording_status_topic_arg,
        rosbag_recording_dir_arg,

        # Nodes
        face_feature_detector_node,
        pose_estimator_node,
        emotion_recognition_node,
        engagement_estimator_node,
        language_learning_node,
        rag_node,
        saver_node,
        proxy_node
    ])