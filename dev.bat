@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo [ERROR] Chua co moi truong .venv. Hay chay: python -m venv .venv ^&^& .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)
echo Starting VieNeu TTS API (dev mode)...
".venv\Scripts\python.exe" api.py
