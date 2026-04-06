from pathlib import Path
import tkinter as tk
from tkinter import filedialog


def run() -> None:
    root = tk.Tk()
    root.title("PRIS Sorter V1")
    root.geometry("720x480")

    selected_path = tk.StringVar(value="")

    def pick_folder() -> None:
        folder = filedialog.askdirectory(title="Select input folder")
        if folder:
            selected_path.set(folder)

    frame = tk.Frame(root, padx=16, pady=16)
    frame.pack(fill=tk.BOTH, expand=True)

    tk.Label(frame, text="Input folder").pack(anchor=tk.W)
    input_row = tk.Frame(frame)
    input_row.pack(fill=tk.X, pady=(4, 12))

    entry = tk.Entry(input_row, textvariable=selected_path)
    entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

    tk.Button(input_row, text="Browse...", command=pick_folder).pack(side=tk.LEFT, padx=(8, 0))

    tk.Label(
        frame,
        text=(
            "Dev bootstrap complete.\n"
            "Next: implement rules editor, preview plan, and move execution."
        ),
        justify=tk.LEFT,
    ).pack(anchor=tk.W)

    root.mainloop()


if __name__ == "__main__":
    run()