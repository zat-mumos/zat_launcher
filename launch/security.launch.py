import sys
from pathlib import Path
import os

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import subprocess

SECURE_NODES = [
    Node(
        package='zat_face_feature_detector',
        executable='face_feature_detector',
    ),
    Node(
        package='zat_pose_estimator',
        executable='pose_estimator',
    ),
    Node(
        package='zat_human_state_estimator',
        executable='emotion_recognition',
    ),
    Node(
        package='zat_human_state_estimator',
        executable='engagement_estimator',
    ),
]

def launch_setup(context):
    # =======================================================
    # Make sure the keystore path is set and exists

    node_keystore = LaunchConfiguration("node_keystore").perform(context)
    absolute_path = Path(node_keystore).expanduser()

    if not absolute_path.is_dir():
        print("The given keystore path is not a directory")
        absolute_path.mkdir(parents=True, exist_ok=True)
        print("Done")
    else:
        print("keystore path for the nodes already exists")
        
    # ===================================================
    # The following section emulates the command:
    # ros2 security create_keystore <keystore_path>
    # to get public and private keystore

    keystore = LaunchConfiguration("keystore").perform(context)
    keystore = Path(keystore)

    if not keystore.exists():
        subprocess.run([
            "ros2", "security", "create_keystore",
            str(keystore)
        ])
        print(f"Your public and private keys are now set in {keystore} directory")

    else:
        print("Your public and private keys already exist")


    list_of_actions = []


    for secure_node in SECURE_NODES:
        # ===================================================
        # The following "ExtecuteProcess" section emulates the command:
        # ros2 security create_enclave <keystore_path> <node_registration>
        # used to get each node enclave files

        package = secure_node.node_package
        executable = secure_node.node_executable
        node_registration = f"/{package}/{executable}"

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

        secure_node._Node__ros_arguments = ["--enclave", node_registration]


        list_of_actions.append(secure_node)
    print(list_of_actions)

    return list_of_actions

    
def generate_launch_description():
    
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