# Odometrie Lidar

## 1. Porniti mediul Gazebo

Inainte de a rula launch-ul, schimbati calea catre fisierul sdf al masinii in py.

```bash
    colcon build --symlink-install --packages-select lab7
    ros2 launch lab7 lab7_launch.py
```

Asteptati lansarea Gazebo. Poate dura ~10 min.

## 2. Deschideti RViz

```bash
    rviz2
```

Adaugati topicurile pe care doriti sa le vizualizati apasand 'Add'->'By topic'. Pentru mesaje de tipul 'Odometry' dezactivati covariante pentru a inlatura sfera galbena.

## 3. Instalati rtabmap

```bash
    sudo apt install ros-humble-rtabmap-ros
```

## 4. Porniti icp_odometry

```bash
    ros2 run rtabmap_odom icp_odometry --ros-args --params-file <path/to/icp.yaml> -r scan:=/scan -r odom:=/icp_odom
```

O alta metoda, mai rapida ca timp de executie pentru a obtine odometrie de la lidar se poate gasi aici: https://github.com/MAPIRlab/rf2o_laser_odometry

# Setup Lidar fizic

Lidarul folosit este https://www.slamtec.com/en/lidar/a1.
Pentru a colecta date de la A1, driverul lui trebuie clonat (barnchul ros2) si build-uit ca pachet ROS: https://github.com/slamtec/rplidar_ros