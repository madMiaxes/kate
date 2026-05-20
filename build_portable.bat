@echo off
cd /d "%~dp0"

echo === Building Elearning Portable ===

if exist venv rmdir /s /q venv
if exist dist rmdir /s /q dist
if exist build rmdir /s /q build

echo [1/4] Creating virtual environment...
python -m venv venv
if errorlevel 1 goto :error

echo [2/4] Installing dependencies...
venv\Scripts\pip.exe install -r requirements.txt
if errorlevel 1 goto :error

echo [3/4] Installing pyinstaller...
venv\Scripts\pip.exe install pyinstaller
if errorlevel 1 goto :error

echo [4/4] Building exe...
venv\Scripts\pyinstaller.exe --onefile --name Elearning --distpath dist --specpath . --add-data "app;app" --add-data "demo_content;demo_content" run.py
if errorlevel 1 goto :error

echo.
echo === Done ===
echo Executable: dist\Elearning.exe
echo.
pause
exit /b 0

:error
echo.
echo [ERROR] Build failed
pause
exit /b 1