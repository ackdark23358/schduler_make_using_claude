@echo off
cls
echo.
echo ========================================
echo Scheduler Stop
echo ========================================
echo.

echo Terminating Python processes...
taskkill /im python.exe /f

echo.
echo ========================================
echo Done
echo ========================================
echo.
pause
