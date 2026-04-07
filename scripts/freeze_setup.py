from cx_Freeze import Executable, setup

build_exe_options = {
    "packages": ["tkinter", "tkinter.scrolledtext"],
    "includes": ["tkinter", "tkinter.scrolledtext", "tkinter.filedialog", "tkinter.messagebox"],
    "include_msvcr": True,
}

setup(
    name="PRIS-Sorter",
    version="0.1.0",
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