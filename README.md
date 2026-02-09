# zat_launcher

This package uses ROS2 humble and is designed to launch the sensor box pipeline. It also describes the necessary steps to run the whole pipeline.

## Installation

* Dependencies
  * [zat_ros2_msgs](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_ros2_msgs.git)
  * [zat_perception](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_perception)
  * [zat_servers](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_servers)
  * [zat_user_interface](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_user_interface)
  * [zat_games](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_games)
  * [zat_rag](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_rag)
  * [zat_saver](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_saver)
  * [consor](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/consor)

* Installation
  1. Create a workspace `mkdir -p zat_ws/src`
  2. Download `zat_launcher` to `zat_ws/src` and run `depedencies.sh`
  3. `source /opt/ros/humble/setup.bash` and `colcon build` in `zat_ws`

  **Important!** Please make sure that the package `ros-humble-vision-msgs` is installed:
  ```bash
  sudo apt install ros-<ros-distro>-vision-msgs
  ```
  For example:
  ```bash
  sudo apt install ros-humble-vision-msgs
  ```

## Usage

This package provides several launch configurations for different sensor scenarios:

### Available Launch Files

1. **`main_launcher.py`** (Master Launcher)
   - Controls both camera and wearable_sensor scenarios via launch arguments
   - Default scenario: camera

2. **`camera_sensor_launch.py`**
   - Launches only the language game processing pipeline:
     - Face feature detection
     - Pose estimation
     - Emotion recognition
     - Engagement estimation
     - Language learning game

3. **`wearable_sensor_launch.py`**
   - Launches the pipeline for wearable sensors
   - Set the `server_ip_args` while launching the wearable_sensor_launch.py
    ```bash
      # For Wearable scenario
      ros2 launch zat_launcher wearable_sensor_launch.py server_ip_arg:=192.168.1.5
   ```

4. **`pipeline.py`** (Legacy)
   - Original launch file that runs both camera and wearable together

### Usage Instructions

#### Launch Arguments
| Argument    | Values       | Default | Description                          |
|-------------|--------------|---------|--------------------------------------|
| `scenario`  | camera, wearable | camera | Select which sensor pipeline to run  |


```bash
# For Wearable scenario
ros2 launch zat_launcher main_launcher.py scenario:=wearable server_ip_arg:=192.168.1.5
```

#### Direct Launch Options
```bash
# Camera-only pipeline
ros2 launch zat_launcher camera_sensor_launch.py

# Wearable-only pipeline
ros2 launch zat_launcher wearable_sensor_launch.py

# Full pipeline (both sensors)
ros2 launch zat_launcher pipeline.py
```



### Troubleshooting

1. **Permission Errors**:
   ```bash
   chmod +x launch/*.py
   ```

2. **Debugging Launch Files**:
   ```bash
   ROS_LOG_DIR=/tmp ros2 launch -d zat_launcher main_launcher.py scenario:=camera
   ```

3. **Verify Installation**:
   ```bash
   ls install/zat_launcher/share/zat_launcher/launch/
   ```
---


  #### Run the http server
  ```
  cd zat_ws/src/zat_servers/zat_http_server/src
  python -m zat_http_server.app
  ```

  #### Run the user interface
  ```
  cd zat_ws/src/zat_user_interface/control_panel
  npm start
  ```

  For the student user interface (language learning game) run:
  ```
  cd zat_ws/src/zat_user_interface/language_learning
  npm start
  ```

  #### Run realsense camera (for language learning scenario)
  ```
  ros2 launch realsense2_camera rs_launch.py camera_name:=<camera_name> serial_no:=<camera_id>
  ```
  for example:
  ```
  ros2 launch realsense2_camera rs_launch.py camera_name:=cam_1 serial_no:=_234222303363
  ```

  > [!important]
  > For running the realsense camera, please install the ROS realsense drivers by following this [guideline](https://github.com/realsenseai/realsense-ros).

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

> [!TIP]
> For more detailed information about ROS 2 Security Integration visit: [ROS 2 DDS-Security integration](http://design.ros2.org/articles/ros2_dds_security.html)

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

> [!TIP]
> Further information on "Setting up Security" can be found at [Ros 2 Documentation](https://docs.ros.org/en/humble/Tutorials/Advanced/Security/Introducing-ros2-security.html)


### Create keys, get the nodes enclaves, and run the full pipeline
- Inside `zat_ws` run the following command to run the pipeline without the SROS encryption
```
ros2 launch zat_launcher wearable_sensor_launch.py
```

- SROS is by default set as "false". To enable the security while running the full pipeline add the security value "true"
```
ros2 launch zat_launcher wearable_sensor_launch.py security:=true
```

- Any other value added to security, will throw an error

> [!NOTE]
> Security feature can only be set before running the pipeline. After that, the process has to be stopped to change it.

### View information

- For every new terminal you open, source your workspace and run
```
cd src/zat_launcher
security_setup.sh
```

- To check nodes or topics use the following commands:
```
ros2 topic list --no-daemon --spin-time 3
ros2 node list --no-daemon --spin-time 3
```

- If everything is setup correctly, you will be able to visualize nodes and topics information. For `echo` use also `--no-daemon` as in the following example:
```
ros2 topic echo </topic_name> --no-daemon --spin-time 3
```


> [!NOTE]
> Public key and enclaves have to be shared among system for a correct decryption. Private key should remain private and not be shared.
