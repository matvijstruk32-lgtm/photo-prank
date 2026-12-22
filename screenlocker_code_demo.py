#! /usr/bin python
# -*- coding: utf-8 -*-

from functools import partial
from tkinter import *
from tkinter import messagebox

wind = Tk()
password = "12345"
lock_text = "Екран заблоковано"
count = 3


def buton(arg):
    enter_pass.insert(END, arg)


def delbuton():
    current = enter_pass.get()
    if current:
        enter_pass.delete(len(current) - 1, END)


def check():
    global count
    if enter_pass.get() == password:
        messagebox.showinfo("ScreenLocker", "Розблоковано")
        wind.destroy()
    else:
        count -= 1
        enter_pass.delete(0, END)
        if count <= 0:
            messagebox.showwarning("ScreenLocker", "Спроби вичерпано. Лічильник скинуто.")
            count = 3
        else:
            messagebox.showwarning("ScreenLocker", f"Невірний пароль. Залишилось спроб: {count}")


def block_close(event=None):
    messagebox.showinfo("ScreenLocker", "Закриття вікна заблоковано. Введіть пароль.")
    return "break"


wind.title("ScreenLocker")
wind["bg"] = "black"

Label(
    wind,
    bg="black",
    fg="white",
    padx=10,
    pady=10,
    text="\nЕКРАН ЗАБЛОКОВАНО\n\n\n",
    font="helvetica 40",
).pack()

Label(wind, bg="black", fg="white", text=lock_text, font="helvetica 32").place(x=210, y=170)

Label(wind, bg="black", fg="white", font="helvetica 22 bold", text="Підказка").place(x=50, y=290)

note = (
    "Це безпечний локальний екран блокування без змін у системі.\n"
    "Пароль за замовчуванням: 12345\n"
    "Кнопки Alt+F4 та Esc заблоковані в межах вікна."
)
T = Text(wind, height=7, width=38, fg="white", bd=0, exportselection=0, bg="black", font="helvetica 18")
T.place(x=50, y=340)
T.insert(INSERT, note)
T.config(state=DISABLED)

Frame(wind, bg="gray", height=490, width=2).pack()

enter_pass = Entry(
    wind,
    bg="black",
    bd=20,
    fg="white",
    show="•",
    font="helvetica 35",
    width=11,
    insertwidth=4,
    justify="center",
)
enter_pass.place(x=715, y=290)

wind.resizable(0, 0)
wind.lift()
wind.attributes("-topmost", True)
wind.after_idle(wind.attributes, "-topmost", True)
wind.attributes("-fullscreen", True)

# Блокуємо закриття через Alt+F4 / хрестик та ігноруємо Escape
wind.protocol("WM_DELETE_WINDOW", block_close)
wind.bind("<Escape>", block_close)
wind.bind("<Alt-F4>", block_close)
wind.bind("<Alt_L>", lambda e: "break")
wind.bind("<Alt_R>", lambda e: "break")

left_value = 20
moving_value = 80

Button(wind, text="1", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "1")).place(x=640 + moving_value, y=450)
Button(wind, text="2", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "2")).place(x=790 + 50, y=450)
Button(wind, text="3", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "3")).place(x=940 + left_value, y=450)
Button(wind, text="4", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "4")).place(x=640 + moving_value, y=540)
Button(wind, text="5", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "5")).place(x=790 + 50, y=540)
Button(wind, text="6", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "6")).place(x=940 + left_value, y=540)
Button(wind, text="7", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "7")).place(x=760 + moving_value, y=630)
Button(wind, text="8", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "8")).place(x=670 + 50, y=630)
Button(wind, text="9", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "9")).place(x=940 + left_value, y=630)
Button(wind, text="0", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=partial(buton, "0")).place(x=790 + 50, y=720)
Button(wind, text="Delete", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=delbuton).place(x=640 + moving_value, y=720)
Button(wind, text="Unlock", bg="#333333", fg="#ffffff", bd=5, height=2, width=7, font="Helvetica 16", command=check).place(x=940 + left_value, y=720)

wind.mainloop()
