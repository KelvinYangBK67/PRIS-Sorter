# PRIS

PRIS is a Windows-first file sorting tool with a simple GUI.

## V1 Goal

Build a stable `.exe` that lets users:

1. Select an input folder manually.
2. Preview file moves based on editable rules.
3. Execute safe moves into date-based target folders.

## Project Layout

```text
src/pris_sorter/       # App source code
tests/                 # Tests
scripts/               # Dev scripts for setup/build/run
```

## Dev Prerequisites

1. Windows 10/11
2. Python 3.11+ installed and available in `PATH`
3. Git

## Quick Start (PowerShell)

```powershell
.\scripts\setup_dev.ps1
.\scripts\run_dev.ps1
```

## Build EXE (planned flow)

```powershell
.\scripts\build_exe.ps1
```
