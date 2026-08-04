@echo off

cd %~dp0

if not exist "venv" (
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
)

taskkill /im rm.exe /f
taskkill /im dmprep.exe /f

venv\Scripts\python.exe main.py