import tkinter as tk


BG = "#050607"
BLUE = "#0078d7"
TOTAL_MS = 30_000
TICK_MS = 100


class SafeScreenDemo:
    def __init__(self, root):
        self.root = root
        self.started_at = None
        self.timer_id = None

        root.title("Safe Screen Demo")
        root.configure(bg=BG)
        root.attributes("-fullscreen", True)
        root.protocol("WM_DELETE_WINDOW", self.exit_demo)
        root.bind("<Escape>", self.exit_demo)
        root.bind("<Control-Shift-q>", self.exit_demo)
        root.bind("<Control-Shift-Q>", self.exit_demo)

        self.container = tk.Frame(root, bg=BG)
        self.container.pack(expand=True, fill="both", padx=48, pady=36)

        tk.Label(
            self.container,
            text="SAFE SIMULATION",
            bg=BG,
            fg="#7cc4ff",
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w")

        self.title = tk.Label(
            self.container,
            text="Демонстрація",
            bg=BG,
            fg="white",
            font=("Segoe UI", 34, "bold"),
        )
        self.title.pack(pady=(70, 18))

        self.message = tk.Label(
            self.container,
            text="Це лише візуальна симуляція. Файли й налаштування не змінюються.",
            bg=BG,
            fg="#dce2e5",
            font=("Segoe UI", 16),
            wraplength=800,
        )
        self.message.pack(pady=12)

        self.progress = tk.IntVar(value=0)
        self.progress_bar = tk.Canvas(
            self.container, height=22, bg="#20272c", highlightthickness=0
        )
        self.progress_bar.pack(fill="x", padx=80, pady=(28, 8))
        self.percent_label = tk.Label(
            self.container,
            text="0%",
            bg=BG,
            fg="white",
            font=("Segoe UI", 20),
        )
        self.percent_label.pack()

        self.status = tk.Label(
            self.container,
            text="Готово до запуску",
            bg=BG,
            fg="#ffeb3b",
            font=("Segoe UI", 15),
        )
        self.status.pack(pady=18)

        self.start_button = tk.Button(
            self.container,
            text="ПОЧАТИ ДЕМОНСТРАЦІЮ",
            command=self.start,
            bg=BLUE,
            fg="white",
            activebackground="#1687e2",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 13, "bold"),
        )
        self.start_button.pack(pady=16)

        tk.Button(
            self.container,
            text="ВИЙТИ З ДЕМОНСТРАЦІЇ (Esc)",
            command=self.exit_demo,
            bg="#333333",
            fg="white",
            activebackground="#4a4a4a",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=10,
            font=("Segoe UI", 11),
        ).pack(side="bottom", pady=12)

    def start(self):
        self.start_button.configure(state="disabled")
        self.started_at = self.root.tk.call("clock", "milliseconds")
        self.update_progress()

    def update_progress(self):
        elapsed = self.root.tk.call("clock", "milliseconds") - self.started_at
        value = min(100, int(elapsed * 100 / TOTAL_MS))
        self.percent_label.configure(text=f"{value}%")

        width = self.progress_bar.winfo_width()
        self.progress_bar.delete("all")
        self.progress_bar.create_rectangle(
            0, 0, width * value / 100, 22, fill=BLUE, width=0
        )

        statuses = [
            "Перевірка демонстраційних елементів…",
            "Симуляція очищення системних файлів…",
            "Симуляція видалення програм…",
            "Симуляція перевірки дисків…",
            "Демонстрацію майже завершено…",
        ]
        self.status.configure(text=statuses[min(4, value // 20)])

        if value >= 100:
            self.title.configure(text="Симуляцію завершено")
            self.message.configure(
                text="Жарт! Комп’ютер і всі дані в безпеці — нічого не видалялось."
            )
            self.status.configure(text="Без змін у системі")
            self.start_button.configure(state="normal", text="ЗАПУСТИТИ ЩЕ РАЗ")
            self.started_at = None
            return

        self.timer_id = self.root.after(TICK_MS, self.update_progress)

    def exit_demo(self, _event=None):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
        self.root.destroy()


if __name__ == "__main__":
    app_root = tk.Tk()
    SafeScreenDemo(app_root)
    app_root.mainloop()
