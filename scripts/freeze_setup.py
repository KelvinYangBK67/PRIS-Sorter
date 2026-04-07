from pathlib import Path
import tomllib

from cx_Freeze import Executable, setup


ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "pyproject.toml").open("rb") as f:
    project_version = tomllib.load(f)["project"]["version"]

build_exe_options = {
    "packages": ["tkinter", "tkinter.scrolledtext"],
    "includes": ["tkinter", "tkinter.scrolledtext", "tkinter.filedialog", "tkinter.messagebox"],
    "include_msvcr": True,
}

setup(
    name="PRIS-Sorter",
    version=project_version,
    description="PRIS V1 file sorter",
    options={"build_exe": build_exe_options},
    executables=[
        Executable(
            "src/pris_sorter/main.py",
            target_name="PRIS-Sorter.exe",
            base="Win32GUI",
        )
    ],
)
