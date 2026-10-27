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
"""
Top-level ROS2 launch file that selects between the "camera" and "wearable" sensing scenarios.
Nodes Launched:
None directly; conditionally includes one of the following launch files based on the 'scenario' argument:
- camera_sensor_launch.py: included when scenario == 'camera'
- wearable_sensor_launch.py: included when scenario == 'wearable'
Parameters:
- scenario (str, choices: ['camera', 'wearable'], default: 'camera')
Description:
This launch file acts as a single entry point for the ZAT system. Depending on the value of the
'scenario' launch argument, it includes either the camera-based sensing pipeline or the
wearable-sensor pipeline.
Author:
Behrouz Ghamkhar <behrouz.ghamkhar@smail.inf.h-brs.de>
"""

from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.substitutions import (
    LaunchConfiguration,
    PathJoinSubstitution,
    PythonExpression,
)
from launch_ros.substitutions import FindPackageShare

from launch import LaunchDescription


def generate_launch_description():
    """Build the top-level launch description for the ZAT system.

    Declares the ``scenario`` argument and conditionally includes either the
    camera or the wearable sensor launch file from the ``zat_launcher`` package.

    Returns:
        LaunchDescription: The ``scenario`` argument and both conditional
        launch-file inclusions.
    """
    # Argument to select which scenario to launch
    scenario_arg = DeclareLaunchArgument(
        'scenario',
        default_value='camera',
        description='Scenario to launch: "camera" or "wearable"',
        choices=['camera', 'wearable']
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

    # Define the wearable launch description
    wearable_launch = IncludeLaunchDescription(
        PathJoinSubstitution([
            FindPackageShare('zat_launcher'),
            'launch',
            'wearable_sensor_launch.py'
        ]),
        condition=IfCondition(
            PythonExpression(["'", LaunchConfiguration('scenario'), "' == 'wearable'"])
        )
    )

    return LaunchDescription([
        scenario_arg,
        camera_launch,
        wearable_launch
    ])
