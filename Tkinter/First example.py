from tkinter import *

root =Tk()
root.title("My Page")
root.geometry("500x300")
width=400
height=300

s_width=root.winfo_screenwidth()
s_height=root.winfo_screenheight()

center_x=int((s_width-width)/2)
center_y=int((s_height-height)/2)

root.geometry(f"{width}x{height}+{center_x}+{center_y}")
root.configure(bg="#11dbfa")



root.resizable(width=False,height=False)

root.mainloop()
