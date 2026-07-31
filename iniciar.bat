@echo off

cd %~dp0

if not exist "venv" (
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
)

venv\Scripts\python.exe main.py