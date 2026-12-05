@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo [ERROR] Chua co moi truong .venv. Hay chay: python -m venv .venv ^&^& .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)
echo Starting VieNeu TTS API (dev mode) at http://127.0.0.1:8000/docs ...
".venv\Scripts\python.exe" -m uvicorn api:app --reload --host 127.0.0.1 --port 8000
