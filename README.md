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

---

This package provides several launch configurations for different sensor scenarios:

### Available Launch Files

1. **`main_launcher.py`** (Master Launcher)
   - Controls both camera and wearable_sensor scenarios via launch arguments
   - Default scenario: camera

2. **`camera_sensor_launch.py`**
   - Launches only the camera processing pipeline:
     - Face feature detection
     - Pose estimation
     - Emotion recognition
     - Engagement estimation

3. **`wearable_sensor_launch.py`**
   - Launches the pipeline for wearable sensors

4. **`pipeline.py`** (Legacy)
   - Original launch file that runs both camera and wearable together

### Usage Instructions

#### Launch Arguments
| Argument    | Values       | Default | Description                          |
|-------------|--------------|---------|--------------------------------------|
| `scenario`  | camera, wearable | camera | Select which sensor pipeline to run  |


```bash
# For Wearable scenario
ros2 launch zat_launcher main_launcher.py scenario:=wearable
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
  cd zat_ws/src/zat_servers/zat_user_interface/control_panel
  npm start
  ```

  #### Abstract structure of the pipeline
  ![image](docs/pipeline.png)

  #### Low-level pipeline structure (rosgraph) for the language learning use case
  ![image](docs/rosgraph.png)
