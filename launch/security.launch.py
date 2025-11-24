from pathlib import Path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess, OpaqueFunction, SetEnvironmentVariable
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import subprocess

SECURE_NODES = [
    # Node(
    #     package='zat_face_feature_detector',
    #     executable='face_feature_detector',
    # ),
    # Node(
    #     package='zat_pose_estimator',
    #     executable='pose_estimator',
    # ),
    # Node(
    #     package='zat_human_state_estimator',
    #     executable='emotion_recognition',
    # ),
    # Node(
    #     package='zat_human_state_estimator',
    #     executable='engagement_estimator',
    # ),
    # Node(
    #     package='zat_rag',
    #     executable='rag',
    # ),
    # Node(
    #     package='zat_saver',
    #     executable='saver',
    # ),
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