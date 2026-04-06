$ErrorActionPreference = "Stop"

if (Get-Command py -ErrorAction SilentlyContinue) {
    $python = "py -3"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $python = "python"
} else {
    throw "Python not found. Install Python 3.11+ and restart terminal."
}

Invoke-Expression "$python -m venv .venv"
Invoke-Expression ".\.venv\Scripts\python -m pip install --upgrade pip"
Invoke-Expression ".\.venv\Scripts\python -m pip install -e .[dev]"

Write-Host "Setup complete. Activate with .\.venv\Scripts\Activate.ps1"