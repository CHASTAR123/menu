from tkinter import *
screen = Tk()

screen.title('basics')
screen.geometry('500x500', )
screen.config(background='red')

menubar = Menu(screen, background = 'yellow')
file = Menu(menubar, tearoff= 0)

menubar.add_cascade(label= 'FILE', menu = file)
file.add_command(label= 'New', command= 'None')
file.add_separator()
file.add_command(label= 'exit', command= screen.destroy)
screen.config(menu =  menubar)

spinbox = Spinbox(screen, from_ = 0, to = 20, buttonbackground= 'blue', state= 'readonly')
spinbox.pack(side = 'top', pady= 20) 


screen.mainloop()