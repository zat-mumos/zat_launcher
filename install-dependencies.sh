# © 2026 Hochschule Bonn-Rhein-Sieg <https://www.h-brs.de/>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General
# Public License for more details.
#
# You should have received a copy of the GNU General Public License along
# with this program. If not, see <https://www.gnu.org/licenses/>.

#
# Description:
#     clones all the subrepositories and installs the dependencies and requirements
#
# Author:
#     Michal Stolarz <michal.stolarz@h-brs.de>
#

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
