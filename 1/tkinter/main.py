#import tkinter as tk
#
#window = tk.Tk()
#window.title('Моя первая программа на tkinter')
#window.geometry('800x600')
#
#label = tk.Label(window, text = 'Hello, world!')
#label.pack()
#
#window.mainloop()



import tkinter as tk

window = tk.Tk()
window.title('07.12.2026')
window.geometry('800x600')
window.config(background='lightblue')

def click():
    print('Кнопка нажата!')
    button_label.config(text='Распакованно!')

label1 = tk.Label(window, text='Стефаненков',
                background='blue',
                foreground='white',
                font=('Arial', 16, 'bold'),
                padx=20,
                pady=10)

label2 = tk.Label(window, text='Вадим',
                background='blue',
                foreground='white',
                font=('Arial', 16, 'bold'),
                padx=20,
                pady=10)

label3 = tk.Label(window, text='ИИ 12/9',
                background='blue',
                foreground='white',
                font=('Arial', 26, 'bold'),
                padx=60,
                pady=20)

label1.pack(pady=30)
label2.pack(pady=10)
label3.pack(pady=60)

button_label = tk.Label(window, text='Открыть подарок!',
                        font=('Arial', 26))
button_label.pack()

button = tk.Button(window, text='Нажми на меня',
                    font=('Arial', 26),
                    command=click)
button.pack()

window.mainloop()