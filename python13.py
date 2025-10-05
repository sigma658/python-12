from tkinter import *
from PIL import Image,ImageTk


window =Tk()
window.title("PASSWORD SIGMA")
window.configure(background='green')
window.geometry('800x600+100+100')
password = 1234

ima = Image.open("/Users/nguyendong/Documents/teky/Storage 1/download.png")
Photo = ImageTk.PhotoImage(ima)

labe = Label(image=Photo)
labe.pack()

hien = Label(window,text="Enter the password", font=('Times New Roman',14,'bold',), width=50,pady= 20)

hien.pack()
entry = Entry(window,bd=7,width=30)
gigachad = entry
entry.pack()

btn = Button(window,text='LOGIN', relief='solid',
             font=('Times New Roman',15,'bold',),padx=20
            ,width=10,heigh=1,fg='black',bg='blue')
btn.pack()

window.mainloop()