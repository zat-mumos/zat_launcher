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
    package_name='physio_sensor'
    camera_topic_arg = DeclareLaunchArgument(
        'camera_topic',
        default_value='/camera/cam_1/color/image_raw',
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
        default_value='0.5',
        description='ROS node timer'
    )

    esense_bash_script_path = DeclareLaunchArgument(
       'esense_bash_script_path',
       default_value=os.path.join(get_package_share_directory(package_name), 'scripts', 'main.sh'),
       description='Path to main.sh bash script for esense sensors'
    )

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

    proxy_node = Node(
        package='zat_proxy',
        executable='python_proxy.py',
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


    physiosensor_node = Node(
        package=package_name,
        executable='publish_esense_data_via_lsl',
        name='esense_physiological_sensors',
        output='screen',
        parameters=[{
            'esense_topic': LaunchConfiguration('esense_topic'),
            'esense_timer': LaunchConfiguration('esense_timer'),
            'esense_bash_script_path' : LaunchConfiguration('esense_bash_script_path')
        }]
    )


    return LaunchDescription([
        camera_topic_arg,
        pub_period_arg,
        face_features_topic_arg,
        pose_topic_arg,
        emotion_topic_arg,
        server_ip_arg,
        engagement_topic_arg,
        pub_http_period_arg,
        camera_endpoint_arg,
        emotion_endpoint_arg,
        engagement_endpoint_arg,
        esense_sensor_arg,
        esense_endpoint_arg,
        esense_sensor_timer,
        esense_bash_script_path,
        face_feature_detector_node,
        pose_estimator_node,
        emotion_recognition_node,
        engagement_estimator_node,
        proxy_node,
        physiosensor_node
    ])
