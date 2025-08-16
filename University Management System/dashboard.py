from re import search
from tkinter import *
import time
import ttkthemes
from tkinter import ttk, PhotoImage, messagebox
import pymysql
import db_config
import subprocess


# Functionality Part
db_config.connect()

def open_studentmanagement():
    root.destroy()
    import sms
    root.destroy()


def open_facultymanagement():
    root.destroy()
    import ems
    root.destroy()


def open_course():
    root.destroy()
    import course
    root.destroy()

def open_enrollment():
    root.destroy()
    import enrollments
    root.destroy()

def open_department():
    root.destroy()
    import department
    root.destroy()

def open_view_operations():
    root.destroy()
    import view_operations

def ilogout():
    if messagebox.askyesno('Confirm', 'Do you want to Logout?'):
        root.destroy()
        import login



    connectWindow = Toplevel()
    connectWindow.grab_set()
    connectWindow.geometry('470x250+530+230')
    connectWindow.title('Database Connection')
    connectWindow.resizable(False, False)

    hostnameLabel = Label(connectWindow, text='Hostname', font=('Arial', 20, 'bold'), fg='red')
    hostnameLabel.grid(row=0, column=0,padx=20)
    hostEntry = Entry(connectWindow, font=('roman',15, 'bold'),bd=2)
    hostEntry.grid(row=0, column=1,padx=40 ,pady=20)

    usernameLabel = Label(connectWindow, text='User Name', font=('Arial', 20, 'bold'), fg='red')
    usernameLabel.grid(row=1, column=0, padx=20)
    usernameEntry = Entry(connectWindow, font=('roman', 15, 'bold'), bd=2)
    usernameEntry.grid(row=1, column=1, padx=40, pady=20)

    passwordLabel = Label(connectWindow, text='Password', font=('Arial', 20, 'bold'), fg='red')
    passwordLabel.grid(row=2, column=0, padx=20)
    passwordEntry = Entry(connectWindow, font=('roman', 15, 'bold'), bd=2,show='*')
    passwordEntry.grid(row=2, column=1, padx=40, pady=20)

    connectButton = ttk.Button(connectWindow,text='Connect',command=connect)
    connectButton.grid(row=3,columnspan=2)

clock_id = None
heading_id = None
count=0
text=''
def heading():
    global text, count, heading_id
    if count == len(S):
        count = 0
        text = ''
    text = text + S[count]
    headingLabel.configure(text=text)
    count = count + 1
    heading_id = headingLabel.after(300, heading)


def clock():
    global clock_id
    date = time.strftime("%m/%d/%Y")
    currentTime = time.strftime("%H:%M:%S")
    datetimeLabel.configure(text=f'    Date:{date}\nTime:{currentTime}')
    clock_id = datetimeLabel.after(1000, clock)



# GUI Part
root=ttkthemes.ThemedTk()

root.get_themes()
root.set_theme("radiance")


root.geometry('1080x700+0+0')
root.resizable(0,0)
root.title('University Management System')

datetimeLabel = Label(root,text='',font=('Goudy Old Style',20,'bold'))
datetimeLabel.place(x=10,y=10)
clock()
S ='University Management System'
headingLabel=Label(root,text='S',font=('Goudy Old Style',30,'bold'),width=22)
headingLabel.place(x=300,y=0)
heading()


leftFrame = Frame(root)
leftFrame.place(x=420, y=100)

logo_img = PhotoImage(file='students1.png')
logoLabel = Label(leftFrame,image=logo_img)
logoLabel.grid(row=0,column=0)

studentButton = ttk.Button(leftFrame,text='Student Management',width=25,command=open_studentmanagement)
studentButton.grid(row=1,column=0,pady=20)

facultyButton = ttk.Button(leftFrame,text='Faculty Management',width=25,command=open_facultymanagement)
facultyButton.grid(row=2,column=0,pady=20)

courseButton = ttk.Button(leftFrame,text='Course Management',width=25,command=open_course)
courseButton.grid(row=3,column=0,pady=20)

departmentButton = ttk.Button(leftFrame,text='Department Details',width=25,command=open_department)
departmentButton.grid(row=4,column=0,pady=20)

enrollmentButton = ttk.Button(leftFrame,text='Enrollments',width=25,command=open_enrollment)
enrollmentButton.grid(row=5,column=0,pady=20)

viewOpsButton = ttk.Button(leftFrame, text='Quick Operations', width=25, command=open_view_operations)
viewOpsButton.grid(row=6, column=0, pady=20)


exitStudentButton = ttk.Button(leftFrame,text='Log out',width=25,command=ilogout)
exitStudentButton.grid(row=7,column=0,pady=20)

root.mainloop()