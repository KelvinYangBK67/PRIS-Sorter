@echo off
setlocal

set "SCRIPT_DIR=%~dp0"
pushd "%SCRIPT_DIR%.." >nul

where powershell >nul 2>&1
if errorlevel 1 (
  echo [ERROR] PowerShell not found.
  popd >nul
  pause
  exit /b 1
)

echo [INFO] Running cx_Freeze build...
powershell -NoProfile -ExecutionPolicy Bypass -File ".\scripts\build_exe_cxfreeze.ps1"
set "EC=%ERRORLEVEL%"

if not "%EC%"=="0" (
  echo [ERROR] Build failed with exit code %EC%.
  popd >nul
  pause
  exit /b %EC%
)

echo [OK] Build completed.
echo [OK] EXE: dist\PRIS-Sorter-cxfreeze\PRIS-Sorter.exe

popd >nul
pause
exit /b 0
