from setuptools import find_packages, setup

package_name = 'pubpackage'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aadidev',
    maintainer_email='aadidev@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'talker = pubpackage.publish:main',
            'server = pubpackage.serv:main',
            'client = pubpackage.client:main',
            'listener = pubpackage.subs:main',
            'gui = pubpackage.gui:main',
            'turtlegui = pubpackage.turtle_control:main'
            ],
    },
    )
