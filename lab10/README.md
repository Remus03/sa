# SLAM

Problema principala a cartografierii este urmatoarea: 

Cum pot plasa punctele de reper din mediu, pe care le observ relativ la sistemul mobil, avand in vedere ca aceasta pozitie este incerta, si incertitudinea creste impreuna cu deplsarea?

Problema a fost initial rezolvata folosind EKF, tratand pozitia reperelor din mediu drept variabile in vectorul de stare. Costul de procesare creste patratic pe masura ce se aduagara repere.

Urmatoarul avans a fost folosirea filtrului de particule, metoda cunoscuta si sub numele de "FastSLAM". Aceasta metoda foloseste un filtru de particule pentru a estima traiectoria robotului. Fiecare particula are o reprezentare a hartii formata din cate un EKF pentru fiecare reper. Observarea unui reper duce la modificarea pozitie pe harta in mod izolat (se trece prin update doar pentru reperul respectiv, nu pentru toate). Aceasta metoda este puternic afectata de drift, neavand o metoda de a corecta eroarea acumulata la revenirea intr-o pozitie vizitata in trecut.

Metoda SoTA pentru SLAM este denumita "Pose Graph Optimization" (PGO). Aceasta metoda aduce imbunatatiri in utilizarea memoriei, viteza de procesare, si o metoda de asociere puternica intre observatii facute in aceasi pozitie, dar la momente diferite in procesul de cartografiere, ce corecteaza mult mai eficient eroarea acumulata.

## PGO si slam_toolbox

[slam_toolbox][1] este un pachet ce foloseste metoda PGO. Fiecare scanare a lidarului este introdusa impreuna cu pozitia curenta din odometrie drept un nod in graf. Muchiile pot fi construite atat pe baza zgomotului de proces, zogomotul senzorilor, sau potrivirea intre scanari. slam_toolbox foloseste doar potrivirea intre scanari.

![Poses](media/poses.png)

Nu este pastrata fiecare scanare. Este util sa adaugam un nod cand el contine informatii noi despre mediu, asadar cand odometrie se modifica peste un anumit prag. Parametrii: _minimum_travel_distance_ si _minimum_travel_heading_, controleaza aceste praguri.

Potrivirea scanarilor se face prin metroda bruta. Se aplica diferite transformari dintr-un interval si se pastreaza cea mai potrivita, daca exista. Cativa parametrii importanti de potrivire sunt: _scan_buffer_size_, _scan_buffer_maximum_scan_distance_, _correlation_search_space_dimension_, _correlation_search_space_resolution_, 
_distance_variance_penalty_,
_angle_variance_penalty_.

![Poses](media/scan_matching.png)

Aceeasi metoda de potrivire se foloseste si pentru procedura de "Loop Closure". La adaugarea unui nod apropiat in pozitie si observatie cu un nod deja prezent in graf, se adauga o constrangere puternica intre cele 2, fiind considerate aceeasi pozitie. Pe baza inceritudinii acumulate intre cele 2, se modifica retroactiv si toate nodurile dintre ele. 

Parametrii de interes sunt: _loop_search_maximum_distance_, _loop_match_minimum_chain_size_, _loop_match_minimum_response_, _loop_match_maximum_variance_coarse_, _loop_search_space_dimension_.

Indicatiile generale pentru reglarea parametrilor de loop closure sunt urmatorele:
* Mariti tolerante daca procedura nu se declanseaza si harta nu se corecteaza. Asta se intampla de obicei pentru ca se acumuleaza prea multa eroare.

* Micosrati tolerantele daca procedura se declanseaza prematur si potriveste 2 noduri in mod eronat.

Corectarea grafului este pasul de optimizare, reprezentat de minimizarea unei erori patrate (LSE). Muchiile, au o valoare nominala data de odometrie. Ele au insa si un grade de "relaxare", in mod intuitiv: "Cat de grea este aceasta muchie/restrictie de deformat". O muchie intre 2 noduri a caror scanari se potrivesc va fi mult mai costisitor de deformat decat una intre 2 noduri cu scanari nepotrivite, afectate de zgomot puternic.

Ceres este framework-ul de optimizare folosit de slam_toolbox. Foloseste Levenberg-Marquardt, o versiune amortizata de Gauss-Newton.


## Simulare

Laboratorul 10 porneste simuatorul cu lumea din Laboratorul 7.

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

[1]: https://github.com/SteveMacenski/slam_toolbox/tree/humble