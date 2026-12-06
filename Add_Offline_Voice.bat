@echo off
chcp 65001 >nul
title MAKS AI Saathi - Offline Gujarati Voice
set "D=C:\Users\HP\Downloads\ace-hackathon"
if not exist "%D%\app.py" (
  echo Folder nathi malyu: %D%
  pause
  exit /b
)
cd /d "%D%"
echo [1/5] Navi files GitHub thi...
set "R=https://raw.githubusercontent.com/generalmaster011-debug/maks-ai-saathi/main"
powershell -NoProfile -Command "$ErrorActionPreference='Stop'; foreach($f in 'app.py','offline_voice.py','requirements.txt','requirements-voice.txt','README.md'){ Invoke-WebRequest -UseBasicParsing -Uri ('%R%/'+$f) -OutFile ('%D%\'+$f) }; Write-Host 'Files OK'"
if errorlevel 1 (
  echo Download fail thayu. Internet check karo.
  pause
  exit /b
)
if not exist .venv (py -3.13 -m venv .venv || python -m venv .venv)
echo [2/5] PyTorch CPU install (200 MB, 3-10 minute)...
.venv\Scripts\python -m pip install -q --upgrade pip
.venv\Scripts\python -m pip install -q torch --index-url https://download.pytorch.org/whl/cpu
if errorlevel 1 (
  echo PyTorch install fail. Internet check karo ane farithi chalavo.
  pause
  exit /b
)
echo [3/5] Voice packages...
.venv\Scripts\python -m pip install -q -r requirements.txt -r requirements-voice.txt
if errorlevel 1 (
  echo Packages install fail. Screenshot Herry ne mokalo.
  pause
  exit /b
)
echo [4/5] Voice model download (120 MB, ek j vaar) ane test...
.venv\Scripts\python offline_voice.py
if errorlevel 1 (
  echo Voice test fail. Upar no error screenshot Herry ne mokalo.
  pause
  exit /b
)
start "" "%D%\test_voice.wav"
echo.
echo Test avaj vagyo? Have app internet vagar pan Gujarati ma bolshe.
echo [5/5] App chalu thay chhe...
call Start.bat
