import tkinter as tk
import random

window = tk.Tk()
window.title("Random project")
window.geometry("800x600")
window.resizable(False, False)
window.configure(background="black")

colors = ["black", "white", "blue", "red",
            "yellow", "green", "purple"]

def button_click():
    label.config(text="Распаковано")
    print("Распаковано")

def reset():
    label.config(text="Нажми чтобы открыть еще раз")
    window.configure(background="black")
    print("Сброс выполнен")

def randomizer():
    number = random.randint(1, 200)
    color = random.choice(colors)
    label.config(text=str(number))
    window.configure(background=color)
    print("Сгенерировано число:", number)
    print("Выбранный цвет:", color)

label = tk.Label(
    window,
    text="Нажми чтобы открыть",
    font=("Arial", 26),
    background="black",
    foreground="white")
label.pack(expand=True)

button1 = tk.Button(
    window,
    text="Нажать",
    font=("Arial", 14),
    command=button_click)
button1.pack(pady=10)

button2 = tk.Button(
    window,
    text="Сброс",
    font=("Arial", 14),
    command=reset)
button2.pack(pady=10)

button3 = tk.Button(
    window,
    text="Рандомайзер",
    font=("Arial", 14),
    command=randomizer)
button3.pack(pady=10)

window.mainloop()