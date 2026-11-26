@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (set "PY=py -3") else (set "PY=python")
%PY% atualizar_funcionarios.py
if errorlevel 1 (
  echo.
  echo Falhou. Veja a mensagem acima ou o atualizacao.log.
  pause
  exit /b 1
)
timeout /t 3 >nul
