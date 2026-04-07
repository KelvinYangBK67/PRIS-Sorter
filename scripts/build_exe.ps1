$ErrorActionPreference = "Stop"

if (-not (Test-Path .venv\Scripts\pyinstaller.exe)) {
    throw "Missing build tool. Run .\scripts\setup_dev.ps1 first."
}

$pyBase = .\.venv\Scripts\python.exe -c "import sys; print(sys.base_prefix)"
$pyLib = Join-Path $pyBase "Lib"
$pyDlls = Join-Path $pyBase "DLLs"
$tkinterPkg = Join-Path $pyLib "tkinter"
$tclRoot = Join-Path $pyBase "tcl"
$tclLib = Join-Path $tclRoot "tcl8.6"
$tkLib = Join-Path $tclRoot "tk8.6"
$tkinterPyd = Join-Path $pyDlls "_tkinter.pyd"
$tclDll = Join-Path $pyDlls "tcl86t.dll"
$tkDll = Join-Path $pyDlls "tk86t.dll"

$required = @($tkinterPkg, $tclLib, $tkLib, $tkinterPyd, $tclDll, $tkDll)
foreach ($item in $required) {
    if (-not (Test-Path $item)) {
        throw "Missing required tkinter runtime file: $item"
    }
}

.\.venv\Scripts\pyinstaller.exe `
  --noconfirm `
  --clean `
  --onefile `
  --windowed `
  --name PRIS-Sorter `
  --paths "$pyLib" `
  --collect-submodules tkinter `
  --add-data "$tkinterPkg;tkinter" `
  --add-data "$tclLib;tcl\tcl8.6" `
  --add-data "$tkLib;tcl\tk8.6" `
  --add-binary "$tkinterPyd;." `
  --add-binary "$tclDll;." `
  --add-binary "$tkDll;." `
  src\pris_sorter\main.py

Write-Host "Build output: dist\PRIS-Sorter.exe"