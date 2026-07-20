# zat_launcher

This package uses ROS2 humble and is designed to launch the sensor box pipeline.  It also describes the necessary steps to run the whole pipeline.

## Tested Environment
   * ROS2 Humble + Ubuntu 22.04

More information:
- install [ROS2 Humble](https://docs.ros.org/en/humble/Installation.html)
- [Setup Instructions](https://ubuntu.com/tutorials/install-ubuntu-desktop#1-overview) for [Ubuntu 22.04](https://releases.ubuntu.com/jammy/)

## Installation & Dependencies

#### Dependencies
  * [zat_ros2_msgs](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_ros2_msgs.git)
  * [zat_perception](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_perception)
  * [zat_servers](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_servers)
  * [zat_user_interface](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_user_interface)
  * [zat_games](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_games)
  * [zat_rag](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_rag)
  * [zat_saver](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_saver)
  * [consor](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/consor)

For a smooth setup, 
- ensure GitLab is [set up preferably with SSH](https://docs.gitlab.com/user/ssh/)
- access to the aforementioned repositories are granted.

#### Installation
The installation steps are mentioned below.  Use a **BASH** shell to execute these commands.

   1. Create a workspace.
         ```
         mkdir -p zat_ws/src
         cd zat_ws/src
         ```
   3. Clone the repository to the *zat_ws/src* directory.
      ```
      git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_launcher.git
      ```
   3. Add all dependencies.  There are 2 ways to do this:
   
      ***Option1:*** If Git with SSH access is already set up:
      ```
      cd zat_launcher
      ```
      Before proceeding further, 
         - Ensure any virtual environments or conda environments are deactivated
         - ROS2 Humble is installed
      ```
      ./install-depedencies.sh
      ```
      Running this command will prompt to enter username and password.  This is because `sudo` commands are run within the script as they are required to install the packages on the system.

      <br>
      
      ***Option2:*** If Git with SSH access is not set up:
      - Within zat_ws/src, manually clone each repository mentioned under *Dependencies* section.
   4. Source ROS and build the workspace.
      ```
      # go to the home directory 
      cd $HOME

      # go to the ROS2 workspace
      cd zat_ws

      # source ROS and build the workspace
      source /opt/ros/humble/setup.bash
      colcon build
      ```


## Usage

There are 2 ways in which the pipeline can be run:
1. Using Linux services
2. With the help of ROS2 packages and launch files


### 1. Using Linux services

Once all dependencies are installed and the system is setup, the pipeline can be run using Linux services.  More information can be found [HERE](https://git.inf.h-brs.de/zat-rhein-ruhr/zat-prototype-demo/zat_launcher/-/tree/documentation/services-bash).

### 2. With the help of ROS2 packages and launch files

In this case, we use the *zat_launcher* ROS2 package.  This package provides several launch configurations for different sensor scenarios.  The choices for sensor scenarios are *camera* and *wearable*.  The available launch files are mentioned below:

#### Available Launch Files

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

#### Usage Instructions

##### Launch Arguments
| Argument    | Values       | Default | Description                          |
|-------------|--------------|---------|--------------------------------------|
| `scenario`  | camera, wearable | camera | Select which sensor pipeline to run  |


##### Launch Options

There are two launch options.
1. Using main_launcher.py
2. Direct launch options
They are discussed in detail below:

###### Using main_launcher.py

```bash
# For Wearable scenario
ros2 launch zat_launcher main_launcher.py scenario:=wearable server_ip_arg:=192.168.1.5
```

```bash
# For camera scenario
ros2 launch zat_launcher main_launcher.py scenario:=camera server_ip_arg:=192.168.1.5
```


###### Direct Launch Options
```bash
# Camera-only pipeline
ros2 launch zat_launcher camera_sensor_launch.py

# Wearable-only pipeline
ros2 launch zat_launcher wearable_sensor_launch.py

# Full pipeline (both sensors)
ros2 launch zat_launcher pipeline.py
```



#### Troubleshooting

1. For **Debugging Launch Files**, the following command can be run:
   ```bash
   ROS_LOG_DIR=<path_to_directory_to_save_log_files> ros2 launch -d zat_launcher main_launcher.py scenario:=camera
   ```
   The `-d` flag enables the debugging output.  The aforementioned command saves the logs to the path specified by the *<path_to_directory_to_save_log_files>*.  This path can be specified by the user.  For example,
   ```
   ROS_LOG_DIR=/home/<user>/zat_ws/tmp ros2 launch -d zat_launcher main_launcher.py scenario:=camera
   ```

2. For **Verifying Installation** has been completely correctly, the following command can be run:
   ```bash
   ls install/zat_launcher/share/zat_launcher/launch/
   ```
   If the installation is completed correctly, on executing the aforementioned command, all available launch files (mentioned in the above Section: *Available Launch Files*) should be listed in the terminal.
---


### Visualise the data

The commands or steps to visualise the data in the front-end or UI is mentioned below.  Run these commands in the home directory.  The home directory is usually `/home/<user>` and is referenced by the `$HOME` variable. 

```
# go to the home directory from any location
cd $HOME
```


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
---
  ### Run realsense camera (for language learning scenario)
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

SROS is a DDS-Security integration built into ROS 2 that enhances security by implementing a Service Plugin Interface (SPI) architecture.  This integration currently includes the following components:

- **Authentication:** Each domain participant must have a public and private key to verify their identity.
- **Access Control:** Governance and permissions files (XML) are required for each domain participant to define and enforce restrictions.
- **Cryptography:** This component manages encryption, decryption, signing, hashing, and more.  Both authentication and access control rely on this plugin to validate signatures.

When you execute the `security.launch.py` file, it generates a `keystore` folder that contains three additional folders: `enclave`, `public`, and `private`.  The `public` and `private` folders are essential for the authentication plugin, while the `enclave` folder includes all the necessary security files for each existing node.

After the keystore files are created, three environment variables are set:
- `ROS_SECURITY_KEYSTORE`: points to the root of the keystore directory tree
- `ROS_SECURITY_ENABLE`: works as a master on/off switch for the security features
- `ROS_SECURITY_STRATEGY`: manages the communication between participants according to their security features

All specified nodes are now running in secure mode.  To test the security feature, open a new terminal and attempt to access the nodes or topics information.  Since all data is encrypted, you will not be able to access it until you activate the environment variables in the new terminal.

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

- SROS is by default set as "false".  To enable the security while running the full pipeline add the security value "true"
```
ros2 launch zat_launcher wearable_sensor_launch.py security:=true
```

- Any other value added to security, will throw an error

> [!NOTE]
> Security feature can only be set before running the pipeline.  After that, the process has to be stopped to change it.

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

- If everything is setup correctly, you will be able to visualize nodes and topics information.  For `echo` use also `--no-daemon` as in the following example:
```
ros2 topic echo </topic_name> --no-daemon --spin-time 3
```


> [!NOTE]
> Public key and enclaves have to be shared among system for a correct decryption.  Private key should remain private and not be shared.
