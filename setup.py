import os

from setuptools import find_packages, setup

package_name = 'zat_launcher'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), [
            'launch/pipeline.py',
            'launch/camera_sensor_launch.py',
            'launch/wearable_sensor_launch.py',
            'launch/main_launcher.py',
            'launch/security.launch.py',
        ])
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Michal Stolarz',
    maintainer_email='michal.stolarz@h-brs.de',
    description='Package for launching the sensor box pipeline',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            #        'run=zat_launcher.run:main'
        ],
    },
)