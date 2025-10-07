from tkinter import *

start = Tk()

start.title('UNDERCLICKER V1.0.1 : Initialisation...')
wx = start.winfo_screenwidth() // 2 - 0
wy = start.winfo_screenheight() // 2 - 200
start.geometry(f'370x100+{wx}+{wy}')
start.resizable(width = False, height = False)
start['bg'] ='black'

label = Label(start, text=" Initialisation en cours...", fg='white', bg='black')
label['font']=('Determination Mono Web', 18)
label.place(x=0, y=35)

start.iconbitmap("image\\icon.ico")


start.mainloop()