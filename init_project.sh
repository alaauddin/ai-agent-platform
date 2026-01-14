#!/bin/bash
# init_project.sh

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Initializing Django project 'config'..."
django-admin startproject config .

echo "Creating Django apps 'core' and 'agents'..."
python manage.py startapp core
python manage.py startapp agents

echo "Project initialized successfully!"
