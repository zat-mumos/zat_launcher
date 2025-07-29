from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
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

    saver_out_topic_arg = DeclareLaunchArgument(
        'saver_out_topic',
        default_value='/zat_saver/status',
        description='Topic with the status of zat_saver.'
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

    saver_node = Node(
        package='zat_saver',
        executable='saver',
        name='saver',
        output='screen',
        parameters=[{
            'pub_period': LaunchConfiguration('pub_period_saver'),
            'out_topic': LaunchConfiguration('saver_out_topic')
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
        face_feature_detector_node,
        pose_estimator_node,
        emotion_recognition_node,
        engagement_estimator_node,
        language_learning_node,
        rag_node,
        saver_node,
        proxy_node
    ])