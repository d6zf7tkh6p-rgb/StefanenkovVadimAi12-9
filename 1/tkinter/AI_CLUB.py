import tkinter as tk

window = tk.Tk()
window.title("AI CLUB")
window.geometry("700x900")
window.configure(bg="#BB2828")

title = tk.Label(window, text="AI CLUB",
                    font=("Arial", 32, "bold"),
                    fg="#ff4242", bg="#101a32")
title.pack(pady=20)

subtitle = tk.Label(window, text="Анкета участника",
                    font=("Arial", 18),
                    fg="white", bg="#101a32")
subtitle.pack(pady=5)


label1 = tk.Label(window, text="Ваше имя",
                    font=("Arial", 16, "bold"),
                    fg="white", bg="#101a32")
label1.pack(pady=15)

entry1 = tk.Entry(window, font=("Arial", 18),
                    bg="#5b345c", fg="white", width=20)
entry1.pack()


label2 = tk.Label(window, text="Ваш возраст",
                    font=("Arial", 16, "bold"),
                    fg="white", bg="#101a32")
label2.pack(pady=20)

entry2 = tk.Entry(window, font=("Arial", 18),
                    bg="#5c345b", fg="white", width=20)
entry2.pack()


label3 = tk.Label(window, text="Интересующая область ИИ",
                    font=("Arial", 16, "bold"),
                    fg="white", bg="#101a32")
label3.pack(pady=20)

entry3 = tk.Entry(window, font=("Arial", 18),
                    bg="#5c345b", fg="white", width=20)
entry3.pack()


message = tk.Label(window, text="Заполните анкету и нажмите кнопку",
                    font=("Arial", 16),
                    bg="#6b1b1b", fg="#ff8be6",
                    padx=20, pady=10)
message.pack(pady=30)


def send():

    name = entry1.get()
    age = entry2.get()
    area = entry3.get()

    if name == "":
        message.config(text="Заполните все поля!")

    elif age == "":
        message.config(text="Заполните все поля!")

    elif area == "":
        message.config(text="Заполните все поля!")

    if name != "" and age != "" and area != "":
        message.config(text="анкета принята Имя: " + name + "Возраст: " + age + "Область ИИ: " + area,
                        fg="#b41d7c")


def clear():

    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    entry3.delete(0, tk.END)

    message.config(text="Заполните анкету и нажмите кнопку",
        fg="#f88787")


button1 = tk.Button(window, text="отправить анкету",
                    font=("Arial", 16, "bold"),
                    bg="#ee4040", fg="white",
                    width=20, command=send)
button1.pack(pady=10)

button2 = tk.Button(window, text="Очистить поля",
                    font=("Arial", 16),
                    bg="#d81111", fg="white",
                    width=22, command=clear)
button2.pack(pady=5)


window.mainloop()