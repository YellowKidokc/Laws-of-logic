@echo off
setlocal
where py >nul 2>&1
if errorlevel 1 (
  python -B "%~dp0station.py" inbox %*
) else (
  py -3 -B "%~dp0station.py" inbox %*
)
set "result=%errorlevel%"
pause
exit /b %result%
