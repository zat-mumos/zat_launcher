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
