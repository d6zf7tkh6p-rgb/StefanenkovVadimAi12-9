import tkinter as tk 

window = tk.Tk()

def show_messange():
    message = user_name.get()

    if message == '':
        final_label.config(text='Введите имя пользователя!',
                        fg = 'red')
    else:
        final_label.config(text=f'Здравствуйте, {message}',
                            fg='black')

welcome_label = tk.Label(window, text='Форма регистрации',
                        font=('Arial', 26, 'bold'),
                        padx=10,
                        pady=10)
welcome_label.pack()

user_label = tk.Label(window, text='Укажите имя пользователя: ',
                    font=('Arial', 16))
user_label.pack()

user_name = tk.Entry(window)
user_name.pack()

send_btn = tk.Button(window, text='Отправить',
                    command=show_messange)
send_btn.pack()

def reset():
    user_name.delete(0, tk.END)
    final_label.config(text='')

reset_btn = tk.Button(window, text='Очистить поле',
                    font=('Arial', 16),
                    command=reset)
reset_btn.pack()

final_label = tk.Label(window, text='')
final_label.pack()

window.mainloop()
