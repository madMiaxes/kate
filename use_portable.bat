@echo off
echo ================================================
echo            Elearning - Guide
echo ================================================
echo.
echo === Project Structure ===
echo.
echo   dist\Elearning.exe  - Executable file
echo   instance\           - SQLite database folder
echo   app\uploads\        - Uploaded files
echo   app\static\         - Static files (CSS, JS)
echo   app\templates\      - HTML templates
echo.
echo === Running ===
echo.
echo   Just run: dist\Elearning.exe
echo   Opens in browser at: http://localhost:5000
echo.
echo === First Run ===
echo.
echo   1. App will create database automatically
echo   2. Create admin account:
echo      - Go to http://localhost:5000/register
echo      - Register
echo      - Set role=admin manually in database
echo   3. Login and start working
echo.
echo === Management ===
echo.
echo   Database:    instance\elearning.db
echo   Logging:     Console output
echo   Stop:        Close terminal or Ctrl+C
echo.
echo ================================================
pause