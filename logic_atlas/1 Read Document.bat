@echo off
setlocal
where py >nul 2>&1
if errorlevel 1 (
  python -B "%~dp0station.py" one %*
) else (
  py -3 -B "%~dp0station.py" one %*
)
set "result=%errorlevel%"
pause
exit /b %result%
