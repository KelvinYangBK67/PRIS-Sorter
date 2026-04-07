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

echo [INFO] Building folder + zip (no standalone versioned exe)...
powershell -NoProfile -ExecutionPolicy Bypass -File ".\scripts\build_exe_cxfreeze.ps1"
set "EC=%ERRORLEVEL%"

if not "%EC%"=="0" (
  echo [ERROR] Build failed with exit code %EC%.
  popd >nul
  pause
  exit /b %EC%
)

echo [OK] Build completed.
echo [OK] Folder: dist\PRIS-Sorter-cxfreeze
for /f %%v in ('".\.venv\Scripts\python.exe" -c "import tomllib, pathlib; p=pathlib.Path(''pyproject.toml''); print(tomllib.loads(p.read_text(encoding=''utf-8''))[''project''][''version''])"') do set VER=%%v
echo [OK] ZIP: dist\PRIS-Sorter-v%VER%-cxfreeze.zip

popd >nul
pause
exit /b 0
