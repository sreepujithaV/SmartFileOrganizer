"""
gui.py

Professional GUI for Smart File Organizer.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from organizer import organize_files, undo_last_operation

selected_folder = ""


def start_application():

    root = tk.Tk()

    root.title("📂 Smart File Organizer Pro")

    root.geometry("850x600")

    root.configure(bg="#1E1E2F")

    root.resizable(False, False)

    # ---------------- Colors ----------------

    BG = "#1E1E2F"
    FG = "white"
    BUTTON = "#4F46E5"

    # ---------------- Heading ----------------

    heading = tk.Label(
        root,
        text="📂 Smart File Organizer Pro",
        bg=BG,
        fg=FG,
        font=("Segoe UI", 22, "bold")
    )

    heading.pack(pady=20)

    # ---------------- Folder Label ----------------

    folder_var = tk.StringVar()

    folder_var.set("No Folder Selected")

    folder_label = tk.Label(
        root,
        textvariable=folder_var,
        bg=BG,
        fg="#A5F3FC",
        wraplength=700,
        font=("Segoe UI", 10)
    )

    folder_label.pack()

    # ---------------- Progress ----------------

    progress = ttk.Progressbar(
        root,
        orient="horizontal",
        length=500,
        mode="indeterminate"
    )

    progress.pack(pady=20)

    # ---------------- Statistics ----------------

    stats = tk.Label(
        root,
        text="Files Organized : 0",
        bg=BG,
        fg="lightgreen",
        font=("Segoe UI", 12)
    )

    stats.pack(pady=5)

    # ---------------- Status ----------------

    status = tk.Label(
        root,
        text="Ready",
        bg=BG,
        fg="orange",
        font=("Segoe UI", 10)
    )

    status.pack(side="bottom", pady=15)

    # ---------------- Functions ----------------

    def browse():

        global selected_folder

        selected_folder = filedialog.askdirectory()

        if selected_folder:
            folder_var.set(selected_folder)

    def organize():

        if selected_folder == "":
            messagebox.showwarning(
                "Folder Required",
                "Please select a folder first."
            )
            return

        try:

            status.config(text="Organizing...")

            progress.start()

            total = organize_files(selected_folder)

            progress.stop()

            stats.config(
                text=f"Files Organized : {total}"
            )

            status.config(
                text="Completed Successfully"
            )

            messagebox.showinfo(
                "Success",
                f"{total} files organized successfully."
            )

        except Exception as e:

            progress.stop()

            status.config(text="Error")

            messagebox.showerror(
                "Error",
                str(e)
            )

    def undo():

        undo_last_operation()

        messagebox.showinfo(
            "Undo",
            "Last operation has been undone."
        )

        status.config(text="Undo Completed")

    # ---------------- Buttons ----------------

    frame = tk.Frame(root, bg=BG)

    frame.pack(pady=30)

    browse_btn = tk.Button(
        frame,
        text="Browse Folder",
        width=18,
        bg=BUTTON,
        fg="white",
        command=browse
    )

    browse_btn.grid(row=0, column=0, padx=10)

    organize_btn = tk.Button(
        frame,
        text="Organize Files",
        width=18,
        bg="green",
        fg="white",
        command=organize
    )

    organize_btn.grid(row=0, column=1, padx=10)

    undo_btn = tk.Button(
        frame,
        text="Undo",
        width=18,
        bg="#E67E22",
        fg="white",
        command=undo
    )

    undo_btn.grid(row=0, column=2, padx=10)

    exit_btn = tk.Button(
        frame,
        text="Exit",
        width=18,
        bg="red",
        fg="white",
        command=root.destroy
    )

    exit_btn.grid(row=0, column=3, padx=10)

    root.mainloop()