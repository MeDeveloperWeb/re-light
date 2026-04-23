@echo off
setlocal
cd /d "%~dp0"
call ".venv\Scripts\activate.bat"
echo Serving %CD% at http://localhost:8000/
python serve.py
endlocal
