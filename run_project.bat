@echo off
cd /d "%~dp0"
title AI Smart Energy Predictor

set "PY=python"
where py >nul 2>&1 && set "PY=py -3"
%PY% --version
if errorlevel 1 (
  echo Python nahi mila. python.org se install karein aur "Add Python to PATH" tick karein.
  pause
  exit /b 1
)

if exist "venv\Scripts\python.exe" venv\Scripts\python.exe -c "pass" >nul 2>&1 || rmdir /s /q venv
if not exist "venv\Scripts\python.exe" %PY% -m venv venv
if not exist "venv\Scripts\python.exe" goto error

set "VPY=venv\Scripts\python.exe"
%VPY% -c "import streamlit, pandas, numpy, plotly, sklearn, sqlalchemy, joblib, openpyxl, reportlab" >nul 2>&1
if errorlevel 1 (
  echo Libraries install ho rahi hain, internet on rakhein...
  %VPY% -m pip install --upgrade pip
  %VPY% -m pip install -r requirements.txt
  if errorlevel 1 goto error
)

echo App start ho rahi hai. Band karne ke liye CTRL+C dabayein.
%VPY% -m streamlit run app.py
pause
exit /b 0

:error
echo.
echo Setup fail hua. Upar wala error copy karke bhejein.
pause
exit /b 1
