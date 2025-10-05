import tkinter as tk
from tkinter import Menu, Label, Button

window = tk.Tk()
window.title("PASSWORD SIGMA")
window.geometry("500x500")

menu = Menu(window)
window.config(menu=menu)
new_item = Menu(menu, tearoff=0)
menu.add_cascade(label='File', menu=new_item)

def win2():
    window2 = tk.Toplevel(window)
    window2.title('Form đăng ký')
    window2.geometry('400x400')
    lab6 = Label(window2, text='You are done part 1')
    lab6.place(x=10, y=50)
btn = Button(window,
             text='LOGIN',
             relief='solid',
             font=('Times New Roman', 15, 'bold'),
             padx=20,
             width=10,
             height=1,
             fg='black',
             bg='blue',
             command=win2)
btn.place(x=200, y=440)

window.mainloop()
