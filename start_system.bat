@echo off
echo ============================================
echo   Starting Inventory Forecasting System
echo ============================================
echo.

echo [1/4] Starting Spark Job (this will open Spark UI)...
start "Spark Job - Inventory Forecasting" cmd /k "python main.py"

echo [2/4] Waiting 8 seconds for Spark to initialize...
timeout /t 8 /nobreak > nul

echo [3/4] Opening Spark Web UI...
start "" "http://localhost:4040"

echo [4/4] Opening Frontend Dashboard...
start "" "frontend/index.html"

echo.
echo ============================================
echo   System Started Successfully!
echo ============================================
echo.
echo - Spark Web UI: http://localhost:4040 (or http://Freaky:4040)
echo - Frontend Dashboard: Opened in browser
echo - Spark Job: Running in separate window
echo.
echo Monitor your Spark jobs, stages, tasks, and executors in real-time!
echo.
echo Press any key to exit this launcher window...
pause > nul
