import os
from setuptools import find_packages, setup

package_name = 'lab10'

data_files = [
    ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
]

for folder in ['launch', 'models', 'params']:
    for root, _, files in os.walk(folder):
        if files:
            data_files.append((
                os.path.join('share', package_name, root),
                [os.path.join(root, filename) for filename in files],
            ))

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=data_files,
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='remus',
    maintainer_email='recomeaga@gmail.com',
    description='Gazebo simulation with ICP odometry and SLAM Toolbox',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [],
    },
)
