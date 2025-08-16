from customtkinter import *
from PIL import Image
from customtkinter import CTkImage
from tkinter import messagebox


def login():
    if username.get()=='' or password.get()=='':
        messagebox.showerror('Error','All fields are required')
    elif username.get()=='Sakib' and password.get()=='sakib321':
        messagebox.showinfo('Success', 'You are now logged in')
        root.destroy()
        import dashboard
        root.destroy()
    else:
        messagebox.showerror('Error','Invalid username or password')

root = CTk()
root.geometry('1080x700+0+0')
root.resizable(False,False)
root.title('Login Page')
image = CTkImage(Image.open('loginCover2.png'),size=(1080,700))
imageLabel = CTkLabel(root,image=image,text='')
imageLabel.place(x=0,y=0)
heading=CTkLabel(root,text='University Management System',bg_color='#F8CC5F',font=('Goudy Old Style',30,'bold'),text_color='dark blue')
heading.place(x=600,y=100)

username = CTkEntry(root,placeholder_text='Enter Your Username',bg_color='#F8CC5F',width=180)
username.place(x=670,y=150)
password = CTkEntry(root,placeholder_text='Enter Your Password',bg_color='#F8CC5F',width=180,show='*')
password.place(x=670,y=200)
loginButton = CTkButton(root,text='Login',bg_color='#F8CC5F',cursor='hand2',command=login)
loginButton.place(x=690,y=250)
root.mainloop()
