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
Description:
    This launch file tests SROS data encryption with the data collected by the sensors,
    allowing decryption only with valid credentials.

Author:
    Paola Rangel Robles <paola.rangel@smail.inf.h-brs.de>
"""

import subprocess
from pathlib import Path

from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    OpaqueFunction,
    SetEnvironmentVariable,
)
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from launch import LaunchDescription

SECURE_NODES = [
    Node(
        package='movella_pkg',
        executable='imu_batch_node',
    ),
    Node(
        package='zat_consor_sync',
        executable='zat_consor',
    ),
    Node(
        package='esense_pkg',
        executable='publish_esense_data_via_lsl',
    ),
    Node(
        package='emotibit_sdk',
        executable='publish_emotibit_data_with_sdk',
    ),
]


def launch_setup(context):
    """Build the launch description for the security launch scenario.

    Args:
        context: Launch context used to resolve the ``keystore`` and
            ``node_keystore`` launch configurations.

    Returns:
        list: Launch actions (environment variables, enclave creation
        processes and secured nodes) in execution order.
    """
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
        ],
            check=False)
        print(f"Your public and private keys are now set in {keystore} directory")

    else:
        print("Skipping keystore creation")

    list_of_actions = []

    # Set global security environment
    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_SECURITY_KEYSTORE',
        value=str(keystore)))
    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_SECURITY_ENABLE',
        value='true'))
    list_of_actions.append(SetEnvironmentVariable(
        name='ROS_SECURITY_STRATEGY',
        value='Permissive'))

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

        # =======================================================
        # Add the arg "enclave" over the list of secure nodes is equivalent to:
        # ros2 run <package> <node> --ros-args --enclave /<package>/<executable>
        # and
        # export ROS_SECURITY_ENCLAVE_OVERRIDE=~/<keystore_path><node_registration>

        secure_node = Node(
            package=package,
            executable=executable,
            arguments=['--ros-args', '--enclave', node_registration],
            # additional_env={
            #     'ROS_SECURITY_ENCLAVE_OVERRIDE': node_registration
            # }
        )
        list_of_actions.append(secure_node)

    return list_of_actions


def generate_launch_description():
    """Build the launch description for the SROS2 security test.

    Declares the ``keystore`` and ``node_keystore`` arguments and registers
    :func:`launch_setup` as an ``OpaqueFunction`` that prepares the keystore and
    enclaves and starts the secured sensor nodes.

    Returns:
        LaunchDescription: The keystore arguments and the setup action.
    """

    ld = LaunchDescription()

    ld.add_action(
        DeclareLaunchArgument(
            name="keystore",
            default_value="keystore",
            description="Path to the folder that contains user secure keys"
        )
    )

    ld.add_action(
        DeclareLaunchArgument(
            name="node_keystore",
            default_value="keystore",
            description="Path to the keystore used by secure nodes"
        )
    )

    ld.add_action(OpaqueFunction(function=launch_setup))

    return ld