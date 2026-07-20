cd ..
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_ros2_msgs.git
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_perception.git
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_servers.git
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_user_interface.git
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_games.git
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/consor
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_rag
git clone git@git.inf.h-brs.de:zat-rhein-ruhr/zat-prototype-demo/zat_saver
cd zat_launcher
pip install -r requirements.txt
sudo apt install ros-humble-vision-msgs
