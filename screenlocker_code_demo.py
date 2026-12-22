import tkinter as tk
from tkinter import messagebox

# Safe fullscreen demo.
# No file deletion, encryption, persistence, or Windows shortcut blocking.
# The app starts fullscreen, but keeps an emergency exit available.

UNLOCK_CODE = "12345"

root = tk.Tk()
root.title("ScreenLocker Demo")
root.configure(bg="black")
root.attributes("-fullscreen", True)

# Ignore Escape and Alt+F4 within this demo window only.
root.bind("<Escape>", lambda event: "break")
root.bind("<Alt-F4>", lambda event: "break")
root.protocol("WM_DELETE_WINDOW", lambda: None)

title = tk.Label(
    root,
    text="SCREENLOCKER",
    bg="black",
    fg="red",
    font=("Arial", 34, "bold")
)
title.pack(pady=(100, 30))

message = tk.Label(
    root,
    text="Enter the unlock code to finish the demo",
    bg="black",
    fg="white",
    font=("Arial", 18)
)
message.pack(pady=20)

code_entry = tk.Entry(
    root,
    show="*",
    justify="center",
    font=("Arial", 24),
    width=14
)
code_entry.pack(pady=20)
code_entry.focus_set()

def unlock():
    if code_entry.get() == UNLOCK_CODE:
        root.destroy()
    else:
        messagebox.showwarning("ScreenLocker", "Incorrect code.")
        code_entry.delete(0, tk.END)
        code_entry.focus_set()

unlock_button = tk.Button(
    root,
    text="UNLOCK",
    font=("Arial", 16, "bold"),
    bg="red",
    fg="white",
    command=unlock,
    width=12
)
unlock_button.pack(pady=15)

# Emergency exit for the person running the demonstration.
exit_button = tk.Button(
    root,
    text="EXIT DEMO (Ctrl+Shift+Q)",
    font=("Arial", 11),
    bg="#333333",
    fg="white",
    command=root.destroy
)
exit_button.pack(side="bottom", pady=25)

root.bind("<Return>", lambda event: unlock())
root.bind("<Control-Shift-q>", lambda event: root.destroy())
root.bind("<Control-Shift-Q>", lambda event: root.destroy())

root.mainloop()
