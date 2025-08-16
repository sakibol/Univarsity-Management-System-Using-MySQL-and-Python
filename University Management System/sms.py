from re import search
from tkinter import *
import time
import ttkthemes
from tkinter import ttk, PhotoImage, messagebox,filedialog
import pandas
import db_config
from db_config import mycursor

if not db_config.is_connected:
    db_config.connect()

# Functionality Part
def toplevel_data(title,button_name,command):
    global screen,idEntry,nameEntry,departmentEntry,emailEntry,addressEntry,genderEntry,dobEntry
    screen = Toplevel()
    screen.title(title)
    screen.grab_set()
    screen.resizable(False, False)
    idLabel = Label(screen, text='ID', font=('times new roman', 20, 'bold'))
    idLabel.grid(row=0, column=0, padx=30, pady=15, sticky=W)
    idEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    idEntry.grid(row=0, column=1, padx=10, pady=15)

    nameLabel = Label(screen, text='Name', font=('times new roman', 20, 'bold'))
    nameLabel.grid(row=1, column=0, padx=30, pady=15, sticky=W)
    nameEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    nameEntry.grid(row=1, column=1, padx=10, pady=15)

    departmentLabel = Label(screen, text='Department', font=('times new roman', 20, 'bold'))
    departmentLabel.grid(row=2, column=0, padx=30, pady=15, sticky=W)
    departmentEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    departmentEntry.grid(row=2, column=1, padx=10, pady=15)

    emailLabel = Label(screen, text='Email', font=('times new roman', 20, 'bold'))
    emailLabel.grid(row=3, column=0, padx=30, pady=15, sticky=W)
    emailEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    emailEntry.grid(row=3, column=1, padx=10, pady=15)

    addressLabel = Label(screen, text='Address', font=('times new roman', 20, 'bold'))
    addressLabel.grid(row=4, column=0, padx=30, pady=15, sticky=W)
    addressEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    addressEntry.grid(row=4, column=1, padx=10, pady=15)

    genderLabel = Label(screen, text='Gender', font=('times new roman', 20, 'bold'))
    genderLabel.grid(row=5, column=0, padx=30, pady=15, sticky=W)
    genderEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    genderEntry.grid(row=5, column=1, padx=10, pady=15)

    dobLabel = Label(screen, text='Date of Birth', font=('times new roman', 20, 'bold'))
    dobLabel.grid(row=6, column=0, padx=30, pady=15, sticky=W)
    dobEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    dobEntry.grid(row=6, column=1, padx=10, pady=15)

    Button = ttk.Button(screen, text=button_name, command=command)
    Button.grid(row=7, columnspan=2, padx=10, pady=15)

    if title=='Update Details':
        indexing = studentTable.focus()
        content = studentTable.item(indexing)
        listdata = content['values']
        idEntry.insert(0, listdata[0])
        nameEntry.insert(0, listdata[1])
        departmentEntry.insert(0, listdata[2])
        emailEntry.insert(0, listdata[3])
        addressEntry.insert(0, listdata[4])
        genderEntry.insert(0, listdata[5])
        dobEntry.insert(0, listdata[6])


def update_student_data():
    query = 'update Student set Name=%s,Department=%s,Email=%s,Address=%s,Gender=%s,DOB=%s where ID=%s'
    db_config.mycursor.execute(query,(nameEntry.get(),departmentEntry.get(),emailEntry.get(),addressEntry.get(),genderEntry.get(),dobEntry.get(),idEntry.get()))
    db_config.db_connection.commit()
    messagebox.showinfo("Success", "Student Data Updated Successfully",parent=screen)
    screen.destroy()
    show_student()

def show_student():
    query = 'select * from Student'
    db_config.mycursor.execute(query)
    fetched_data = db_config.mycursor.fetchall()
    studentTable.delete(*studentTable.get_children())
    for data in fetched_data:
        studentTable.insert('', END, values=data)

def delete_student():
    indexing = studentTable.focus()
    content= studentTable.item(indexing)
    content_id=content['values'][0]
    query='delete from Student where ID=%s'
    db_config.mycursor.execute(query,(content_id,))
    db_config.db_connection.commit()
    messagebox.showinfo("Deleted", "Student has been deleted!")
    show_student()

def search_student():
    def search_student_data():
        query = 'select * from Student where ID = %s'
        db_config.mycursor.execute(query,(idEntry.get(),))
        studentTable.delete(*studentTable.get_children())
        fetched_data = db_config.mycursor.fetchall()
        if not fetched_data:
            messagebox.showinfo("No Result", "No student found with the provided ID.", parent=search_window)
        else:
            for data in fetched_data:
                studentTable.insert('', END, values=data)


    search_window = Toplevel()
    search_window.title("Search Student")
    search_window.grab_set()
    search_window.resizable(False, False)

    idLabel = Label(search_window, text='ID', font=('times new roman', 20, 'bold'))
    idLabel.grid(row=0, column=0, padx=30, pady=15, sticky=W)
    idEntry = Entry(search_window, font=('times new roman', 20, 'bold'), width=20)
    idEntry.grid(row=0, column=1, padx=10, pady=15)

    search_studentButton = ttk.Button(search_window, text='Search', command=search_student_data)
    search_studentButton.grid(row=7, columnspan=2, padx=10, pady=15)


def add_studentData():
    if idEntry.get() == '' or nameEntry.get() == '' or departmentEntry.get() == '' or emailEntry.get() == '' or addressEntry.get == '' or genderEntry.get() == '' or dobEntry.get() == '':
        messagebox.showerror('Error','Please fill all fields',parent=screen)
    else:
        query = 'insert into Student (ID, Name, Department, Email, Address, Gender, DOB) values (%s,%s,%s,%s,%s,%s,%s)'

        values = (
            idEntry.get(), nameEntry.get(), departmentEntry.get(), emailEntry.get(),
            addressEntry.get(), genderEntry.get(), dobEntry.get()

        )
        try:
            db_config.mycursor.execute(query, values)
            db_config.db_connection.commit()
            # messagebox.showinfo('Success', 'Student added successfully', parent=add_window)
            result=messagebox.askyesno('Success', 'Student Added Successfully.Do you want to clean the form?',parent=screen)
            if result:
                idEntry.delete(0, END)
                nameEntry.delete(0, END)
                departmentEntry.delete(0, END)
                emailEntry.delete(0, END)
                addressEntry.delete(0, END)
                genderEntry.delete(0, END)
                dobEntry.delete(0, END)

            else:
                pass

            show_student()

        except Exception as e:
            messagebox.showerror('Error', f'Error inserting data: {e}', parent=screen)
            return


def export_data():
    url=filedialog.asksaveasfilename(defaultextension='.csv')
    indexing = studentTable.get_children()
    newlist=[]
    for data in indexing:
        content=studentTable.item(data)
        detalist=content['values']
        newlist.append(detalist)
    table=pandas.DataFrame(newlist,columns=['ID','Name','Department','Email','Address','Gender','DOB'])
    table.to_csv(url,index=False)
    messagebox.showinfo('Export Success', 'Data exported successfully.')


import subprocess

def iexit():
    if messagebox.askyesno('Confirm', 'Do you want to return to Dashboard?'):
        root.destroy()
        import dashboard
        root.destroy()


def open_deleted_students():
    root.destroy()
    import deleted_students




def clock():
    date =time.strftime("%m/%d/%Y")
    currentTime = time.strftime("%H:%M:%S")
    datetimeLabel.configure(text=f'    Date:{date}\nTime:{currentTime}')
    datetimeLabel.after(1000,clock)



# GUI Part
root=ttkthemes.ThemedTk()

root.get_themes()
root.set_theme("radiance")


root.geometry('1080x700+0+0')
root.resizable(0,0)
root.title('Student Management')

datetimeLabel = Label(root,text='',font=('Goudy Old Style',20,'bold'))
datetimeLabel.place(x=10,y=10)
clock()

headingLabel=Label(root,text='Student Management',font=('Goudy Old Style',35,'bold'),width=22)
headingLabel.place(x=300,y=0)


# connectButton = ttk.Button(root,text='Connect to Database',command=connect_database)
# connectButton.place(x=900,y=0)

leftFrame = Frame(root)
leftFrame.place(x=70, y=100)

logo_img = PhotoImage(file='students1.png')
logoLabel = Label(leftFrame,image=logo_img)
logoLabel.grid(row=0,column=0)

addStudentButton = ttk.Button(leftFrame,text='Add Student',width=25,state=DISABLED,command=lambda :toplevel_data('AddStudent','Add Student',add_studentData))
addStudentButton.grid(row=1,column=0,pady=20)

searchStudentButton = ttk.Button(leftFrame,text='Search Student',width=25,state=DISABLED,command=search_student)
searchStudentButton.grid(row=2,column=0,pady=20)

deleteStudentButton = ttk.Button(leftFrame,text='Delete Student',width=25,state=DISABLED,command=delete_student)
deleteStudentButton.grid(row=3,column=0,pady=20)

updateStudentButton = ttk.Button(leftFrame,text='Update Student',width=25,state=DISABLED,command=lambda :toplevel_data('Update Details','Update',update_student_data))
updateStudentButton.grid(row=4,column=0,pady=20)

showStudentButton = ttk.Button(leftFrame,text='Show Student',width=25,state=DISABLED,command=show_student)
showStudentButton.grid(row=5,column=0,pady=20)

exportStudentButton = ttk.Button(leftFrame,text='Export Data',width=25,state=DISABLED,command=export_data)
exportStudentButton.grid(row=6,column=0,pady=20)

exitStudentButton = ttk.Button(leftFrame,text='Exit',width=25,command=iexit)
exitStudentButton.grid(row=7,column=0,pady=20)

if db_config.is_connected:
    addStudentButton.config(state=NORMAL)
    searchStudentButton.config(state=NORMAL)
    deleteStudentButton.config(state=NORMAL)
    updateStudentButton.config(state=NORMAL)
    showStudentButton.config(state=NORMAL)
    exportStudentButton.config(state=NORMAL)
else:
    messagebox.showerror("Database Error", "Could not connect to the database. Please check your connection.")

rightFrame = Frame(root)
rightFrame.place(x=350, y=100, width=720, height=600)

tableFrame = Frame(rightFrame)
tableFrame.pack(fill=BOTH, expand=True)

# Scrollbars go inside tableFrame
scrollbarX = Scrollbar(tableFrame, orient=HORIZONTAL)
scrollbarY = Scrollbar(tableFrame, orient=VERTICAL)

studentTable = ttk.Treeview(
    tableFrame,
    columns=('StudentId', 'Name', 'Email', 'Address', 'Gender', 'DOB', 'Enrollment Date'),
    xscrollcommand=scrollbarX.set,
    yscrollcommand=scrollbarY.set,
)

scrollbarX.config(command=studentTable.xview)
scrollbarY.config(command=studentTable.yview)

studentTable.heading('StudentId', text='Student ID')
studentTable.heading('Name', text='Name')
studentTable.heading('Email', text='Email')
studentTable.heading('Address', text='Address')
studentTable.heading('Gender', text='Gender')
studentTable.heading('DOB', text='DOB')
studentTable.heading('Enrollment Date', text='Enrollment Date')
studentTable.config(show='headings')

# Layout inside tableFrame using grid
studentTable.grid(row=0, column=0, sticky='nsew')
scrollbarY.grid(row=0, column=1, sticky='ns')
scrollbarX.grid(row=1, column=0, sticky='ew')

# Allow tableFrame to expand the Treeview
tableFrame.grid_rowconfigure(0, weight=1)
tableFrame.grid_columnconfigure(0, weight=1)

deletedStudentButton = ttk.Button(root,text='Deleted Students', width=25, command=open_deleted_students)
deletedStudentButton.place(x=900,y=0)

root.mainloop()