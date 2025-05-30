# zat_launcher

This package uses ROS2 humble and is designed to launch the sensor box pipeline. It also describes the necessary steps to run the whole pipeline.

## Installation

* Dependencies
  * [zat_ros2_msgs](https://git.inf.h-brs.de/zat-rhein-ruhr/zat_ros2_msgs)
  * [zat_perception](https://git.inf.h-brs.de/zat-rhein-ruhr/zat_perception)
  * [zat_servers](https://git.inf.h-brs.de/zat-rhein-ruhr/zat_servers)
  * [zat_user_interface](https://git.inf.h-brs.de/zat-rhein-ruhr/zat_user_interface)
* Installation
  1. Create a workspace `mkdir -p zat_ws/src`
  2. Download `zat_launcher` to `zat_ws/src` and run `depedencies.sh`
  3. `source /opt/ros/humble/setup.bash` and `colcon build` in `zat_ws`

## Usage
  
  #### Run the realsense camera 
  ```
  ros2 launch realsense2_camera rs_launch.py camera_name:=cam_1 serial_no:=_234222303363
  ```

  #### Run the sensor box pipeline
  ```
  source install/setup.bash
  ros2 launch zat_launcher pipeline.py
  ```

  #### Run the http server
  ```
  cd zat_ws/src/zat_servers/zat_http_server/src
  python -m zat_http_server.app
  ```

  #### Run the user interface
  ```
  cd zat_ws/src/zat_servers/zat_user_interface/control_panel
  npm start
  ```

  #### Abstract structure of the pipeline
  ![image](docs/pipeline.png)

  #### Low-level pipeline structure (rosgraph) for the language learning use case
  ![image](docs/rosgraph.png)


# SROS Information

SROS is a DDS-Security integration built into ROS 2 that enhances security by implementing a Service Plugin Interface (SPI) architecture. This integration currently includes the following components:

- **Authentication:** Each domain participant must have a public and private key to verify their identity.
- **Access Control:** Governance and permissions files (XML) are required for each domain participant to define and enforce restrictions.
- **Cryptography:** This component manages encryption, decryption, signing, hashing, and more. Both authentication and access control rely on this plugin to validate signatures.

When you execute the `security.launch.py` file, it generates a `keystore` folder that contains three additional folders: `enclave`, `public`, and `private`. The `public` and `private` folders are essential for the authentication plugin, while the `enclave` folder includes all the necessary security files for each existing node.

After the keystore files are created, three environment variables are set:
- `ROS_SECURITY_KEYSTORE`: points to the root of the keystore directory tree
- `ROS_SECURITY_ENABLE`: works as a master on/off switch for the security features
- `ROS_SECURITY_STRATEGY`: manages the communication between participants according to their security features

All specified nodes are now running in secure mode. To test the security feature, open a new terminal and attempt to access the nodes or topics information. Since all data is encrypted, you will not be able to access it until you activate the environment variables in the new terminal.

[!TIP]
For more detailed information about ROS 2 Security Integration visit: [ROS 2 DDS-Security integration](http://design.ros2.org/articles/ros2_dds_security.html)

## Enable SROS step by step

- Install required dependencies
``` 
sudo apt update
sudo apt install libssl-dev
```

- Enable security features in the default RMW layer (FastRPTS)
```
colcon build --symlink-install --cmake-args -DSECURITY=ON --packages-select fastrtps rmw_fastrtps_cpp rmw_fastrtps_dynamic_cpp rmw_fastrtps_shared_cpp
```

[!TIP]
Further information on "Setting up Security" can be found at [Ros 2 Documentation](https://docs.ros.org/en/humble/Tutorials/Advanced/Security/Introducing-ros2-security.html)


### Create keys and get the nodes enclaves
- Inside `zat_ws` run
```
ros2 launch zat_launcher security.launch.py
```
