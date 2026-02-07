from tkinter import *
from datetime import date

window = Tk()
window.title("widgets")
window.geometry("600x300")
window.configure(bg="#EBA5A5")

lbl = Label(text="Hey there!" ,fg="white", bg="#4B0D1B",height=1,width=300 )
namelbl = Label(text="Enter youe full name" ,fg="white", bg="#6A162A",height=1,width=300 )
nameentery=Entry()

def display():
    name=nameentery.get()
    global message
    message='Welcome to the application! \n Todays date is: '
    greet="hello "+name+" \n"
    textbx.insert(END,greet)
    textbx.insert(END,message)
    textbx.insert(END,date.today())

textbx= Text(height=3)
btn= Button(text="Begin",command=display,height=1,bg="#480616",fg="white")


lbl.pack()
namelbl.pack()
nameentery.pack()
btn.pack()
textbx.pack()
window.mainloop()