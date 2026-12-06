# Localizare si SLAM pe platforma fizica

Pachetul 'lab9'

## 1. Testarea odometriei
Pentru testarea odometrit sunt necesare pe masina:
* Driverul RPlidar
* rtabmap/rf2o_laser_odometry
* Modificarea drepturilot pentru interfata USB: sudo chmod 777 /dev/ttyUSB0. Modificarea trebuie facuta pentru fiecare terminal nou. Pentru o modificare persistenta, creati un udev rule.

Pe masina:
```bash
    ros2 launch lab9 odometry_launch
```

Pe PC:
```bash
    rviz2
```


## 2. SLAM
Pachetul standard pentru SLAM in ROS2 este slam_toolbox. Trebuie instalat atat pe masina.

Pe masina:
```bash
    sudo apt install ros-humble-slam-toolbox
    ros2 launch lab9 slam_launch
```

Pentru a salva harta:
```bash
    ros2 run nav2_map_server map_saver_cli -f </path/to/map/yaml>
```


Pe PC:
```bash
    ros2 launch slam_toolbox rviz_launch
```


## 3. Localizare folosind AMCL

Pe masina:
```bash
    ros2 launch lab9 localization_launch.py map:=</path/to/map/yaml>
```