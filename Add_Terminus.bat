@echo off
chcp 65001 >nul
title MAKS AI - Terminus 1 setup
echo [1/3] Ollama update tapasi rahya chhiye...
where winget >nul 2>nul && winget upgrade --id Ollama.Ollama -e --accept-source-agreements --accept-package-agreements
echo.
echo [2/3] Terminus 1 model download (1.3 GB)...
ollama pull compactintelligence/terminus-1
if errorlevel 1 (
  echo.
  echo Download na thayu. ollama.com/download thi navu Ollama install karo, pachhi aa file fari chalavo.
  pause
  exit /b
)
echo.
echo [3/3] Test: Bharat ni rajdhani?
ollama run compactintelligence/terminus-1 --think=false "ભારતની રાજધાની કઈ છે? એક વાક્યમાં ગુજરાતીમાં જવાબ આપો."
echo.
echo Taiyar! Have MAKS AI ane MAKS Bot offline ma Terminus 1 vaparshe.
pause
