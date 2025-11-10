from setuptools import setup, find_packages

setup(
    name='task-management-api',
    version='1.0.0',
    description='A Flask-based REST API for managing users and tasks',
    author='Demo Project',
    python_requires='>=3.8',
    packages=find_packages(),
    install_requires=[
        'Flask==2.0.3',
        'Flask-SQLAlchemy==2.5.1',
        'Flask-CORS==3.0.10',
        'Werkzeug==2.0.3',
        'SQLAlchemy==1.4.46',
    ],
    extras_require={
        'dev': [
            'pytest==7.1.3',
            'pytest-cov==3.0.0',
            'flake8',
            'pylint',
        ]
    },
    entry_points={
        'console_scripts': [
            'task-api=app:main',
        ],
    },
)
