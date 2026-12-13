# SLAM

Problema principala a cartografierii este urmatoarea: 

Cum pot plasa punctele de reper din mediu, pe care le observ relativ la sistemul mobil, avand in vedere ca aceasta pozitie este incerta, si incertitudinea creste impreuna cu deplsarea?

Problema a fost initial rezolvata folosind EKF, tratand pozitia reperelor din mediu drept variabile in vectorul de stare. Costul de procesare creste patratic pe masura ce se aduagara repere.

Urmatoarul avans a fost folosirea filtrului de particule, metoda cunoscuta si sub numele de "FastSLAM". Aceasta metoda foloseste un filtru de particule pentru a estima traiectoria robotului. Fiecare particula are o reprezentare a hartii formata din cate un EKF pentru fiecare reper. Observarea unui reper duce la modificarea pozitie pe harta in mod izolat (se trece prin update doar pentru reperul respectiv, nu pentru toate). Aceasta metoda este puternic afectata de drift, neavand o metoda de a corecta eroarea acumulata la revenirea intr-o pozitie vizitata in trecut.

Metoda SoTA pentru SLAM este denumita "Pose Graph Optimization" (PGO). Aceasta metoda aduce imbunatatiri in utilizarea memoriei, viteza de procesare, si o metoda de asociere puternica intre observatii facute in aceasi pozitie, dar la momente diferite in procesul de cartografiere, ce corecteaza mult mai eficient eroarea acumulata.

## PGO


## Simulare

Laboratorul 10 porneste simuatorul cu lumea din din Laboratorul 7.

1. Construiti pachetele necesare si activati mediul de lucru:

```bash
sudo apt install ros-humble-gazebo-ros-pkgs ros-humble-rtabmap-ros ros-humble-slam-toolbox
colcon build --symlink-install --packages-up-to lab10
source install/setup.bash
```

2. Porniti simularea completa si slam_toolbox:

```bash
ros2 launch lab10 slam_launch.py
```

Fisierul de lansare utilizeaza implicit `params/lab10_params.yaml`. Daca este necesar, suprascrieti-l sau modificati pozitia initiala a masinii prin argumentele de lansare:

```bash
ros2 launch lab10 slam_launch.py params_file:=/path/to/params.yaml x_pose:=-2.0 y_pose:=0.5
```

Pentru a rula numai simularea si odometria ICP:

```bash
ros2 launch lab10 odometry_launch.py
```