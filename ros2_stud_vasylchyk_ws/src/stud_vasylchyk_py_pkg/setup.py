from setuptools import find_packages, setup

package_name = 'stud_vasylchyk_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vasylchyk',
    maintainer_email='vasylchyk@example.com',
    description='ROS 2 Jazzy Python package for Samostiyna 1',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'stud_vasylchyk_subscriber = stud_vasylchyk_py_pkg.student_subscriber:main',
            'stud_vasylchyk_dht11_replay = stud_vasylchyk_py_pkg.dht11_replay_node:main',
        ],
    },
)
