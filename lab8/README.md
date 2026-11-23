# Filtrul de Particule

Implementarea standard intalnita in ROS se gaseste in biblioteca Nav2, in nodul 'amcl'. Urmati pasii de mai jos pentru a rula filtrul:

## 1. Instalare Nav2

```bash
    sudo apt update
    sudo apt install \
        ros-humble-navigation2 \
        ros-humble-nav2-bringup
```

## 2. Lansarea Rviz

```bash
    rviz2
```

Adaugati topicul 'map' pentru vizualizare si schimbati Realibility Policy in 'Transient Local'

## 3. Lansarea mediului Gazebo

```bash
    ros2 launch lab8 lab8_launch.py 
```

## 4. Lansarea filtrului

```bash
    ros2 launch nav2_bringup localization_launch.py map:=<path/to/map.yaml> params_file:=<path/to/params.yaml> use_sim_time:=true
```

## 5. Teleoperare

```bash
    ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Filtrul neceista o estimare initiala, ce poate fi data din rviz, si are output dupa o deplasare initiala.

# TEMA
Implementati filtrul de particule pentru deplasare in spatiu 2D. Folositi puncte de reper in mediu alese arbitrar de voi, fata de care sa masurati distanta cu o anumita eroare de masurare.

Implementati:
* Un model de miscare adecvat, cu zgomot de proces                              0.2p
* Mecanismul de genereare initiala a particulelor si a importantei fiecareia    0.2p
* Pasul de propagare a particulelor                                             0.2p
* Pasul de recalculare al importantei dupa o masuratoare                        0.2p
* Mecanismul de resampling al pariculelor                                       0.2p
* O convergenta sesizabila a inceritudinii                                      0.2p