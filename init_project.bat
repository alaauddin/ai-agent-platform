@echo off
REM init_project.bat

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Upgrading pip...
python -m pip install --upgrade pip

echo Installing dependencies...
pip install -r requirements.txt

echo Initializing Django project 'config'...
django-admin startproject config .

echo Creating Django apps 'core' and 'agents'...
python manage.py startapp core
python manage.py startapp agents

echo Project initialized successfully!
