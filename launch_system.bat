@echo off
title Inventory Forecasting System Launcher
color 0A

echo.
echo ========================================================================
echo                INVENTORY FORECASTING SYSTEM LAUNCHER
echo ========================================================================
echo.
echo [1/3] Starting Spark Session and Running Demo...
echo.

start "Spark Web UI - Inventory Forecasting" cmd /k "python spark_ui_demo.py"

echo [2/3] Waiting for Spark to initialize...
timeout /t 10 /nobreak > nul

echo.
echo [3/3] Opening Dashboard and Spark UI...
echo.

start "" "http://Freaky:4040"
start "" "http://localhost:4040"
start "" "frontend/index.html"

echo.
echo ========================================================================
echo                    SYSTEM LAUNCHED SUCCESSFULLY!
echo ========================================================================
echo.
echo     Frontend Dashboard: Opened in your browser
echo     Spark Web UI:       http://localhost:4040 or http://Freaky:4040
echo     Backend Job:        Running in separate window
echo.
echo     Check the Spark UI to see:
echo     - Jobs: 5 completed operations
echo     - Stages: Detailed task breakdown
echo     - Storage: Cached data
echo     - Executors: Resource usage
echo.
echo ========================================================================
echo.
echo Press any key to close this launcher window...
pause > nul
exit
