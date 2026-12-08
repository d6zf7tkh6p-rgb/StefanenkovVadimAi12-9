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
window.geometry('400x300')

label1 = tk.Label(window, text = 'Стефаненков')
label2 = tk.Label(window, text = 'Вадим')
label3 = tk.Label(window, text = 'ИИ 12/9')
label1.pack()
label2.pack()
label3.pack()