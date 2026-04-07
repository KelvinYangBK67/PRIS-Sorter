$ErrorActionPreference = "Stop"

if (-not (Test-Path .venv\Scripts\python.exe)) {
    throw "Missing .venv. Run .\scripts\setup_dev.ps1 first."
}

$version = .\.venv\Scripts\python.exe -c "import tomllib, pathlib; p=pathlib.Path('pyproject.toml'); print(tomllib.loads(p.read_text(encoding='utf-8'))['project']['version'])"
$version = $version.Trim()
if (-not $version) {
    throw "Unable to read version from pyproject.toml"
}

$distDir = "dist"
$buildDir = Join-Path $distDir "PRIS-Sorter-cxfreeze"
$zipPath = Join-Path $distDir ("PRIS-Sorter-v{0}-cxfreeze.zip" -f $version)

if (Test-Path $buildDir) {
    Remove-Item -LiteralPath $buildDir -Recurse -Force
}
if (Test-Path $zipPath) {
    Remove-Item -LiteralPath $zipPath -Force
}

.\.venv\Scripts\python.exe scripts\freeze_setup.py build_exe --build-exe $buildDir

$mainExe = Join-Path $buildDir "PRIS-Sorter.exe"
if (-not (Test-Path $mainExe)) {
    throw "Build did not produce $mainExe"
}

Compress-Archive -Path (Join-Path $buildDir '*') -DestinationPath $zipPath -CompressionLevel Optimal

Write-Host "Build folder: $buildDir"
Write-Host "ZIP package: $zipPath"
