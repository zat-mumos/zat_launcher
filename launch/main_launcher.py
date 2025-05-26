#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution, PythonExpression
from launch_ros.substitutions import FindPackageShare
from launch.conditions import IfCondition

def generate_launch_description():
    # Argument to select which scenario to launch
    scenario_arg = DeclareLaunchArgument(
        'scenario',
        default_value='camera',
        description='Scenario to launch: "camera" or "esense"',
        choices=['camera', 'esense']
    )

    # Define the camera launch description
    camera_launch = IncludeLaunchDescription(
        PathJoinSubstitution([
            FindPackageShare('zat_launcher'),
            'launch',
            'camera_sensor_launch.py'
        ]),
        condition=IfCondition(
            PythonExpression(["'", LaunchConfiguration('scenario'), "' == 'camera'"])
        )
    )

    # Define the esense launch description
    esense_launch = IncludeLaunchDescription(
        PathJoinSubstitution([
            FindPackageShare('zat_launcher'),
            'launch',
            'esense_sensor_launch.py'
        ]),
        condition=IfCondition(
            PythonExpression(["'", LaunchConfiguration('scenario'), "' == 'esense'"])
        )
    )

    return LaunchDescription([
        scenario_arg,
        camera_launch,
        esense_launch
    ])
