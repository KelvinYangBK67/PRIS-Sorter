$ErrorActionPreference = "Stop"

if (-not (Test-Path .venv\Scripts\python.exe)) {
    throw "Missing .venv. Run .\scripts\setup_dev.ps1 first."
}

.\.venv\Scripts\python.exe scripts\freeze_setup.py build_exe --build-exe dist\PRIS-Sorter-cxfreeze
Write-Host "Build output: dist\PRIS-Sorter-cxfreeze\PRIS-Sorter.exe"