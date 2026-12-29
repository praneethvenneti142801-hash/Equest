@echo off
setlocal
cd /d "%~dp0"
echo.
echo Starting EcoQuest Python website...
echo Your default browser will open automatically.
echo Keep this window open while using EcoQuest.
echo.
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 EcoQuest.py
) else (
    python EcoQuest.py
)
echo.
echo EcoQuest has stopped. Press any key to close this window.
pause >nul
