# Services-bash
This folders includes Bash scripts that implement Linux services. Used to run the following zat packages as soon as the system starts
1. zat_launcher (wearable_sensor_launch.py)
2. zat_saver
3. Consor (zat_consor_synch)
4. zat_servers
5. zat_user_interface

### Files included
Place the below files in this folder: `/usr/local/bin`
1. detect-ip.sh
2. start_zat_sensor_koffer.sh
3. start-flask-server.sh
4. start-react-app.sh


Place the below files in this folder: `/etc/systemd/system`
1. flask-service.service
2. network-ready.service
3. react-app.service
4. ros2_launch.service

To enable the services:

```
sudo systemctl enable flask-service.service network-ready.service react-app.service ros2_launch.service
```

To start the services
```
sudo systemctl start flask-service.service network-ready.service react-app.service ros2_launch.service
```

To stop the services:
```
sudo systemctl stop flask-service.service network-ready.service react-app.service ros2_launch.service
```

To disable the services:
```
sudo systemctl disable flask-service.service network-ready.service react-app.service ros2_launch.service
```

## Logging

To view the logs of a service:

```
journalctl -u service_name
```
Example:

```
journalctl -u react-app.service
```

To export a log file  for a specific service with specific dates:
```
sudo journalctl -u service_name --since "{start_date}" --untill "{end_date}" > log_name.txt
```
Example:

```
sudo journalctl -u react-app.service --since "2026-01-19" --untill "2026-01-20" > react_logs.txt
sudo journalctl -u react-app.service --since today > react_daily_logs.txt
```

