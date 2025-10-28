from tkinter import *

screen = Tk()
screen.title('Login Page')
screen.geometry('500x500')
screen.config(background='red')

Label(screen, text='Welcome to My Gaming Website', background='red', foreground='blue').place(x=100, y=50)
 
Label(screen, text='Username:', background='red',foreground='white').place(x=80, y=150)
username = Entry(screen, width=30, font=('Arial', 14))
username.place(x=180, y=150)

Label(screen, text='Password:', background='red',foreground='white',bd= 5, borderwidth= 5, relief= RAISED ,anchor = CENTER, activebackground= 'blue').place(x=80, y=200)
password = Entry(screen, width=30, font=('Arial', 14), background='red',foreground='white',bd= 5, borderwidth= 5, relief= RAISED ,justify= 'center')
password.place(x=180,y=200)

Button(screen,text='Login',width= 15 , height= 2, cursor= 'hand2',bd = 5, borderwidth= 5, relief= RAISED).place(x=200, y=260)

screen.mainloop()
