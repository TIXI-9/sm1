# Самостійна робота 1 — ROS 2 Jazzy (`stud_vasylchyk`)

**Виконавець:** Васильчик Артем Юрійович  
**Робочий простір:** `~/ros2_stud_vasylchyk_ws`  
**Простір топіків:** `/stud_vasylchyk/temperature/*`  
**Дата перевірки:** 27 грудня 2026 р.

## Короткий підсумок
- Базову інфраструктуру проєкту (`stud_vasylchyk_cpp_pkg`, `stud_vasylchyk_pkg`, `stud_vasylchyk_py_pkg`) зібрано та перевірено.
- Через вихід з ладу датчика DHT11 (за погодженням із викладачем) та несумісність нативного середовища **Ubuntu 26.04.1 LTS + Python 3.14** із бінарним релізом **ROS 2 Jazzy** (очікує Python 3.12), запуск вузла і перевірку топіків виконано в ізольованому контейнері **Docker** (`osrf/ros:jazzy-desktop`, контейнер `ros2_jazzy`).
- Реалізовано та зареєстровано в `setup.py` вузол відтворення `stud_vasylchyk_dht11_replay` (`stud_vasylchyk_esp32`), який публікує значення температури навколо базового показника з допуском `±1.0 °C` у топік `/stud_vasylchyk/temperature/celsius`.

## Структура та реалізація
- `src/stud_vasylchyk_py_pkg/stud_vasylchyk_py_pkg/dht11_replay_node.py` — параметризований видавець (`last_temp_c`, `tolerance_c`, `period_s`), тип повідомлення `std_msgs/msg/Float32`.
- `src/stud_vasylchyk_py_pkg/setup.py` — додано точку входу `stud_vasylchyk_dht11_replay = stud_vasylchyk_py_pkg.dht11_replay_node:main`.

## Відтворення запуску (Docker `ros2_jazzy`)
1. Копіювання пакета та збірка:
   ```bash
   sudo docker exec ros2_jazzy mkdir -p /root/ros2_ws/src
   sudo docker cp ~/ros2_stud_vasylchyk_ws/src/stud_vasylchyk_py_pkg ros2_jazzy:/root/ros2_ws/src/
   sudo docker exec -it ros2_jazzy bash -lc 'cd /root/ros2_ws && source /opt/ros/jazzy/setup.bash && colcon build --packages-select stud_vasylchyk_py_pkg && source install/setup.bash && ros2 pkg executables stud_vasylchyk_py_pkg'
   ```
2. Запуск вузла відтворення:
   ```bash
   sudo docker exec -it ros2_jazzy bash -lc 'source /opt/ros/jazzy/setup.bash && source /root/ros2_ws/install/setup.bash && ros2 run stud_vasylchyk_py_pkg stud_vasylchyk_dht11_replay --ros-args -p last_temp_c:=22.0 -p tolerance_c:=1.0 -p period_s:=1.0'
   ```
3. Перевірка вузлів, топіків і потоку:
   ```bash
   sudo docker exec -it ros2_jazzy bash -lc 'source /opt/ros/jazzy/setup.bash && source /root/ros2_ws/install/setup.bash && ros2 node list && ros2 topic list && timeout 6 ros2 topic echo /stud_vasylchyk/temperature/celsius'
   ```

## Доказові матеріали (`docs/`)
- `docs/stage10_replay_and_echo.png` — поклади сюди свій скріншот паралельного запуску `stud_vasylchyk_dht11_replay`, виводу `ros2 node list`, `ros2 topic list` та `ros2 topic echo /stud_vasylchyk/temperature/celsius`.
