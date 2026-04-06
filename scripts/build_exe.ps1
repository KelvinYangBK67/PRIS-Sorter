$ErrorActionPreference = "Stop"

if (-not (Test-Path .venv\Scripts\pyinstaller.exe)) {
    throw "Missing build tool. Run .\scripts\setup_dev.ps1 first."
}

.\.venv\Scripts\pyinstaller.exe --noconfirm --clean --onefile --windowed --name PRIS-Sorter src\pris_sorter\main.py
Write-Host "Build output: dist\PRIS-Sorter.exe"