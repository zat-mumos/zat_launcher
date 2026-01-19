#!/bin/bash
source /opt/ros/humble/setup.bash
cd ~
cd zat_ws
source install/setup.bash
# to mount and add the recordings
sudo cryptsetup luksOpen /dev/sdb1 sn-backup-1
sudo mount /dev/mapper/sn-backup-1 /home/zat/secure_mount
sudo chown zat:zat /home/zat/secure_mount
# Source - https://stackoverflow.com/a
my_ip=$(ip route get 8.8.8.8 | awk -F"src " 'NR==1{split($2,a," ");print a[1]}')
ros2 launch zat_launcher wearable_sensor_launch.py server_ip_arg:=$my_ip 