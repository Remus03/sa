# Filtrul de Particule

Implementarea standard intalnita in ROS se gaseste in biblioteca Nav2, in nodul 'amcl'. Urmati pasii de mai jos pentru a rula filtrul:

## 1. Instalare Nav2

```bash
    sudo apt update
    sudo apt install \
        ros-humble-navigation2 \
        ros-humble-nav2-bringup \
        ros-humble-nav2-minimal-tb\*
```

## 2. Lansarea mediului Gazebo

```bash
    ros2 launch lab8 lab8_launch.py 
```

## 3. Lansarea Rviz

```bash
    rviz2
```

## 4. Lansarea filtrului

```bash
    ros2 launch nav2_bringup localization_launch.py map:=/home/remus/sa_ws/src/sa/lab8/map/map.yaml params_file:=/home/remus/sa_ws/src/sa/lab8/params/nav2_params.yaml use_sim_time:=true
```

## 5. Teleoperare

```bash
    ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Filtrul neceista o estimare initiala, ce poate fi data din rviz, si are output dupa o deplasare initiala.