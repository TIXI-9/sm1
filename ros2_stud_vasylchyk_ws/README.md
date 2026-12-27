# Самостійна робота 1 — ROS 2 Jazzy (`stud_vasylchyk`)

- **Виконавець:** Васильчик Артем Юрійович
- **Робочий простір (хост):** `~/ros2_stud_vasylchyk_ws`
- **Пакети в робочому просторі:** `stud_vasylchyk_cpp_pkg`, `stud_vasylchyk_pkg`, `stud_vasylchyk_py_pkg`
- **Простір топіків:** `/stud_vasylchyk/temperature/*`
- **Контейнер перевірки:** Docker `osrf/ros:jazzy-desktop` (ім’я контейнера `ros2_jazzy`)
- **Дата перевірки:** 27 грудня 2026 р.

---

## Зміст
1. [Мета та вхідні умови](#1-мета-та-вхідні-умови)
2. [Етап 1. Перевірка початкової конфігурації `setup.py` та структури пакетів](#етап-1-перевірка-початкової-конфігурації-setuppy-та-структури-пакетів)
3. [Етап 2. Реєстрація вузла відтворення `stud_vasylchyk_dht11_replay`](#етап-2-реєстрація-вузла-відтворення-stud_vasylchyk_dht11_replay)
4. [Етап 3. Помилка прав доступу під час нативного `colcon build`](#етап-3-помилка-прав-доступу-під-час-нативного-colcon-build)
5. [Етап 4. Несумісність Python 3.14 та ROS 2 Jazzy на хості](#етап-4-несумісність-python-314-та-ros-2-jazzy-на-хості)
6. [Етап 5. Діагностика `PATH`, `PYTHONPATH` та бінарників Python](#етап-5-діагностика-path-pythonpath-та-бінарників-python)
7. [Етап 6. Перевірка версії Ubuntu 26.04.1 LTS та доступності Docker](#етап-6-перевірка-версії-ubuntu-26041-lts-та-доступності-docker)
8. [Етап 7. Перевірка служби Docker та стану контейнера `ros2_jazzy`](#етап-7-перевірка-служби-docker-та-стану-контейнера-ros2_jazzy)
9. [Етап 8. Перевірка робочого простору всередині контейнера](#етап-8-перевірка-робочого-простору-всередині-контейнера)
10. [Етап 9. Копіювання пакета в контейнер і перша спроба збірки](#етап-9-копіювання-пакета-в-контейнер-і-перша-спроба-збірки)
11. [Етап 10. Уточнення директорії `/root/ros2_ws/src` у контейнері](#етап-10-уточнення-директорії-rootros2_wssrc-у-контейнері)
12. [Етап 11. Успішна збірка `stud_vasylchyk_py_pkg` у контейнері](#етап-11-успішна-збірка-stud_vasylchyk_py_pkg-у-контейнері)
13. [Етап 12. Запуск replay-вузла та перевірка топіків (`ros2 node list`, `ros2 topic list`, `ros2 topic echo`)](#етап-12-запуск-replay-вузла-та-перевірка-топіків-ros2-node-list-ros2-topic-list-ros2-topic-echo)
14. [Висновки](#висновки)

---

## 1. Мета та вхідні умови
Мета роботи — підготувати, зібрати та перевірити функціональність пакета `stud_vasylchyk_py_pkg` у середовищі **ROS 2 Jazzy** для проєкту `stud_vasylchyk`, а також сформувати повний звіт із доказами виконання.

Через апаратну несправність датчика DHT11 (за погодженням із викладачем) використано вузол відтворення `dht11_replay_node.py`, який публікує значення температури навколо останнього валідного показника з допуском $\pm 1.0\,^\circ\text{C}$ у топік `/stud_vasylchyk/temperature/celsius`. Оскільки на хості встановлено **Ubuntu 26.04.1 LTS** із **Python 3.14**, а бінарні пакети ROS 2 Jazzy зібрані під Python 3.12, збірку та запуск виконано в контейнері Docker `osrf/ros:jazzy-desktop`.

---

## Етап 1. Перевірка початкової конфігурації `setup.py` та структури пакетів
Перевірено вміст `src/stud_vasylchyk_py_pkg/setup.py` та наявність пакетів у `src/`. На старті в `console_scripts` був зареєстрований лише `stud_vasylchyk_subscriber`.

![Початковий стан setup.py та структура пакетів](docs/results_photos/stage01_setup_py_initial.png)

---

## Етап 2. Реєстрація вузла відтворення `stud_vasylchyk_dht11_replay`
До `src/stud_vasylchyk_py_pkg/setup.py` додано точку входу `stud_vasylchyk_dht11_replay = stud_vasylchyk_py_pkg.dht11_replay_node:main`, щоб вузол запускався стандартною командою `ros2 run`.

![Доданий запис stud_vasylchyk_dht11_replay у setup.py](docs/results_photos/stage02_setup_py_entry_point.png)

---

## Етап 3. Помилка прав доступу під час нативного `colcon build`
Під час спроби перезібрати `stud_vasylchyk_py_pkg` у `~/ros2_stud_vasylchyk_ws` виникла помилка `Permission denied` під час запису у `build/stud_vasylchyk_py_pkg/stud_vasylchyk_py_pkg.egg-info/entry_points.txt` (артефакти збірки раніше належали іншому власнику/середовищу).

![Помилка прав доступу під час colcon build](docs/results_photos/stage03_colcon_permission_denied.png)

---

## Етап 4. Несумісність Python 3.14 та ROS 2 Jazzy на хості
Після виправлення прав `colcon build` завершився, але виклик `ros2 pkg executables` впав із `ModuleNotFoundError: No module named 'rclpy._rclpy_pybind11'`, оскільки система підставила інтерпретатор Python 3.14 замість очікуваного для Jazzy Python 3.12.

![Конфлікт Python 3.14 та ROS 2 Jazzy](docs/results_photos/stage04_python314_mismatch.png)

---

## Етап 5. Діагностика `PATH`, `PYTHONPATH` та бінарників Python
Команда `which -a python3`, вивід змінних оточення та `ls -la /usr/bin/python3*` підтвердили, що `/usr/bin/python3` є символьним посиланням на `python3.14`, а `PYTHONPATH` містить шляхи для `python3.14` і `python3.12`.

![Перевірка змінних оточення та бінарників Python](docs/results_photos/stage05_env_python314_check.png)

---

## Етап 6. Перевірка версії Ubuntu 26.04.1 LTS та доступності Docker
Перевірено `/etc/os-release`, політику пакетів `python3.12` та наявність `/usr/bin/docker`. Підтверджено, що хост працює на Ubuntu 26.04.1 LTS (Resolute Raccoon), тому найбезпечніший шлях — ізольований запуск ROS 2 Jazzy у Docker.

![Версія Ubuntu 26.04.1 LTS та перевірка Docker](docs/results_photos/stage06_ubuntu_2604_docker_check.png)

---

## Етап 7. Перевірка служби Docker та стану контейнера `ros2_jazzy`
Служба `docker.service` активна, образ `osrf/ros:jazzy-desktop` завантажений, а контейнер `ros2_jazzy` перебуває у стані `Up`.

![Статус Docker-демона та список контейнерів і образів](docs/results_photos/stage07_docker_status_and_ps.png)

---

## Етап 8. Перевірка робочого простору всередині контейнера
Перевірено каталоги `/home` та `/root` усередині `ros2_jazzy`. Локальний воркспейс хоста не змонтований у контейнер через bind-mount, хоча в `/root` уже наявні службові каталоги `.colcon` та `.ros`.

![Перевірка шляхів та воркспейсу всередині контейнера](docs/results_photos/stage08_container_workspace_check.png)

---

## Етап 9. Копіювання пакета в контейнер і перша спроба збірки
Виконано `docker cp` пакета `stud_vasylchyk_py_pkg` у `/root/ros2_ws/src/`, але подальший виклик повернув помилку відсутності `/root/ros2_ws` у очікуваному стані.

![Копіювання пакета та помилка шляху в контейнері](docs/results_photos/stage09_docker_cp_error.png)

---

## Етап 10. Уточнення директорії `/root/ros2_ws/src` у контейнері
Контрольна перевірка `ls -la /root/ros2_ws/src` підтвердила, що цільову директорію потрібно створити явно перед копіюванням.

![Повторна перевірка директорії всередині контейнера](docs/results_photos/stage10_container_ls_error.png)

---

## Етап 11. Успішна збірка `stud_vasylchyk_py_pkg` у контейнері
Після `mkdir -p /root/ros2_ws/src`, копіювання пакета та `colcon build --packages-select stud_vasylchyk_py_pkg` збірка завершилася успішно (`Finished <<< stud_vasylchyk_py_pkg`), а `ros2 pkg executables` показав обидва виконувані файли: `stud_vasylchyk_dht11_replay` і `stud_vasylchyk_subscriber`.

![Успішна збірка пакета та список виконуваних вузлів](docs/results_photos/stage11_container_build_success.png)

---

## Етап 12. Запуск replay-вузла та перевірка топіків (`ros2 node list`, `ros2 topic list`, `ros2 topic echo`)
У паралельних терміналах запущено вузол відтворення з параметрами `last_temp_c:=22.0`, `tolerance_c:=1.0`, `period_s:=1.0` та виконано перевірку графа ROS 2. Ліве вікно показує стабільну публікацію значень у межах `21.00–22.88 °C`, праве — активні вузли, топік `/stud_vasylchyk/temperature/celsius` і фактичне отримання даних через `ros2 topic echo`.

![Паралельний запуск вузла відтворення та перевірка топіків](docs/stage10_replay_and_echo.png)

---

## Висновки
- Пакет `stud_vasylchyk_py_pkg` успішно зібрано та перевірено в середовищі **ROS 2 Jazzy** у контейнері `ros2_jazzy`.
- Вузли `stud_vasylchyk_dht11_replay` та `stud_vasylchyk_subscriber` коректно реєструються та виявляються через `ros2 pkg executables`.
- Топік `/stud_vasylchyk/temperature/celsius` стабільно отримує значення температури в заданому коридорі $\pm 1.0\,^\circ\text{C}$, що підтверджує виконання завдання попри відсутність справного датчика DHT11 та конфлікт версій Python на хості.
