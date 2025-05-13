# Enable SROS step by step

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


## Create keys and get the nodes enclaves
- Inside `zat_ws` run
```
ros2 launch zat_launcher security.launch.py
```
