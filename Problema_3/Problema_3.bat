@echo off
echo ==============================================
echo Ejecutando ^Problema 3 - conjetura de collatz en enteros de un intervalo [p,q] (Python)
echo ==============================================

REM Verifica si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo No se detectó una instalación de Python.
    echo Por favor instala Python y agrega 'python' al PATH del sistema.
    pause
    exit /b
)

echo.
echo Ejecutando el programa...
echo ----------------------------------------------
python Problema3.py
echo ----------------------------------------------
pause