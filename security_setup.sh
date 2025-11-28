source install/setup.bash
ROS_DOMAIN_ID=0
export ROS_SECURITY_KEYSTORE=../../keystore
export ROS_SECURITY_ENABLE=true
export ROS_SECURITY_STRATEGY=Enforce
export ROS_SECURITY_ENCLAVE_OVERRIDE=/movella_pkg/imu_batch_node
