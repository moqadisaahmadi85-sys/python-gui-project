from  tkinter import *


window=Tk()
window.geometry("600x400")
window.title("FORM")

lbl=Label(window,text="Name:",font=("Algerian",16),padx=10,pady=8)
lbl.place(x=20,y=50)


lblu=Label(window,text="Password:",font=("Algerian",16),padx=10,pady=8)
lblu.place(x=20,y=90)



user=Entry(window,width=40,font=("Algerian",16))
user.place(x=200,y=50)

password=Entry(window,width=40,font=("Algerian",16))
password.place(x=200,y=90)

LoginBtn=Button(window,text="Login")
LoginBtn.place(x=350,y=150)


window.mainloop()