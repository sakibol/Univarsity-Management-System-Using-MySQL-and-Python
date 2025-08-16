from tkinter import *
import time
import ttkthemes
from tkinter import ttk, messagebox, filedialog
import db_config
import pandas
from db_config import mycursor
from datetime import datetime

# Utility Functions
def toplevel_data(title, button_name, command):
    global screen, facultyIDEntry, nameEntry, emailEntry, addressEntry, genderEntry, joiningDateEntry, salaryEntry, departmentIDEntry
    screen = Toplevel()
    screen.title(title)
    screen.grab_set()
    screen.resizable(False, False)

    # Labels and Entries
    fields = [
        ('Faculty ID', 'facultyIDEntry'),
        ('Name', 'nameEntry'),
        ('Email', 'emailEntry'),
        ('Address', 'addressEntry'),
        ('Gender', 'genderEntry'),
        ('Joining Date', 'joiningDateEntry'),
        ('Salary', 'salaryEntry'),
        ('Department ID', 'departmentIDEntry')
    ]

    entries = {}

    for i, (label_text, var_name) in enumerate(fields):
        label = Label(screen, text=label_text, font=('times new roman', 20, 'bold'))
        label.grid(row=i, column=0, padx=30, pady=10, sticky=W)
        entry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
        entry.grid(row=i, column=1, padx=10, pady=10)
        entries[var_name] = entry

    facultyIDEntry = entries['facultyIDEntry']
    nameEntry = entries['nameEntry']
    emailEntry = entries['emailEntry']
    addressEntry = entries['addressEntry']
    genderEntry = entries['genderEntry']
    joiningDateEntry = entries['joiningDateEntry']
    salaryEntry = entries['salaryEntry']
    departmentIDEntry = entries['departmentIDEntry']

    Button(screen, text=button_name, command=command).grid(row=8, columnspan=2, pady=20)

    if title == 'Update Details':
        selected = facultyTable.focus()
        content = facultyTable.item(selected)
        data = content['values']
        if data:
            facultyIDEntry.insert(0, data[0])
            nameEntry.insert(0, data[1])
            emailEntry.insert(0, data[2])
            addressEntry.insert(0, data[3])
            genderEntry.insert(0, data[4])
            joiningDateEntry.insert(0, data[5])
            salaryEntry.insert(0, data[6])
            departmentIDEntry.insert(0, data[7])

def add_faculty():
    if any(e.get() == '' for e in [facultyIDEntry, nameEntry, emailEntry, addressEntry, genderEntry, joiningDateEntry, salaryEntry, departmentIDEntry]):
        messagebox.showerror('Error', 'All fields are required', parent=screen)
        return

    try:
        query = 'INSERT INTO Faculty VALUES (%s,%s,%s,%s,%s,%s,%s,%s)'
        values = (
            int(facultyIDEntry.get()), nameEntry.get(), emailEntry.get(), addressEntry.get(),
            genderEntry.get(), joiningDateEntry.get(), int(salaryEntry.get()), int(departmentIDEntry.get())
        )
        db_config.mycursor.execute(query, values)
        db_config.db_connection.commit()
        messagebox.showinfo('Success', 'Faculty added successfully', parent=screen)
        screen.destroy()
        show_faculty()
    except Exception as e:
        messagebox.showerror('Error', f'{e}', parent=screen)

def update_faculty():
    query = '''UPDATE Faculty SET Name=%s, Email=%s, Address=%s, Gender=%s, 
                Joining_Date=%s, Salary=%s, DepartmentID=%s WHERE FacultyID=%s'''
    values = (
        nameEntry.get(), emailEntry.get(), addressEntry.get(), genderEntry.get(),
        joiningDateEntry.get(), salaryEntry.get(), departmentIDEntry.get(), facultyIDEntry.get()
    )
    db_config.mycursor.execute(query, values)
    db_config.db_connection.commit()
    messagebox.showinfo("Success", "Faculty updated successfully", parent=screen)
    screen.destroy()
    show_faculty()

def delete_faculty():
    selected = facultyTable.focus()
    values = facultyTable.item(selected, 'values')
    if not values:
        return
    db_config.mycursor.execute('DELETE FROM Faculty WHERE FacultyID=%s', (values[0],))
    db_config.db_connection.commit()
    messagebox.showinfo("Deleted", "Faculty deleted successfully")
    show_faculty()

def open_deleted_faculty():
    root.destroy()
    import deleted_faculty



def show_faculty():
    db_config.mycursor.execute('SELECT * FROM Faculty')
    rows = db_config.mycursor.fetchall()
    facultyTable.delete(*facultyTable.get_children())
    for row in rows:
        facultyTable.insert('', END, values=row)



from datetime import datetime



def assigned_courses():
    selected = facultyTable.focus()
    values = facultyTable.item(selected, 'values')
    if values:
        faculty_id = values[0]
        query = '''SELECT Course.CourseName FROM Teacher
                   JOIN Course ON Teacher.CourseID = Course.CourseID
                   WHERE Teacher.FacultyID = %s'''
        db_config.mycursor.execute(query, (faculty_id,))
        result = db_config.mycursor.fetchall()
        if result:
            courses = "\n".join([r[0] for r in result])
            messagebox.showinfo("Assigned Courses", f"Courses assigned to {values[1]}:\n\n{courses}")
        else:
            messagebox.showinfo("Assigned Courses", f"No courses assigned to {values[1]}.")


def assign_course_popup():
    selected = facultyTable.focus()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a faculty member first.")
        return

    values = facultyTable.item(selected, 'values')
    faculty_id = values[0]
    faculty_name = values[1]

    popup = Toplevel()
    popup.title("Assign Course")
    popup.geometry("400x250")
    popup.grab_set()

    Label(popup, text=f"Assign Course to: {faculty_name}", font=('Arial', 14, 'bold')).pack(pady=10)

    Label(popup, text="Select Course:", font=('Arial', 12)).pack(pady=5)

    course_combo = ttk.Combobox(popup, font=('Arial', 12), state='readonly', width=30)
    db_config.mycursor.execute("SELECT CourseID, CourseName FROM Course")
    courses = db_config.mycursor.fetchall()
    course_dict = {f"{name} (ID: {cid})": cid for cid, name in courses}
    course_combo['values'] = list(course_dict.keys())
    course_combo.pack(pady=10)

    def assign():
        selected_course = course_combo.get()
        if not selected_course:
            messagebox.showerror("Error", "Please select a course.", parent=popup)
            return

        course_id = course_dict[selected_course]

        try:
            db_config.mycursor.execute(
                "INSERT INTO Teacher (FacultyID, CourseID) VALUES (%s, %s)",
                (faculty_id, course_id)
            )
            db_config.db_connection.commit()
            messagebox.showinfo("Success", f"Course assigned to {faculty_name}", parent=popup)
            popup.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Could not assign course: {e}", parent=popup)

    # ttk.Button(popup, text="Assign", font=('Arial', 12), command=assign).pack(pady=15)
    assign_btn = ttk.Button(popup, text="Assign", command=assign)
    assign_btn.pack(pady=15)



def export_faculty():
    file = filedialog.asksaveasfilename(defaultextension='.csv')
    if file:
        data = []
        for item in facultyTable.get_children():
            data.append(facultyTable.item(item)['values'])
        df = pandas.DataFrame(data, columns=['FacultyID', 'Name', 'Email', 'Address', 'Gender', 'Joining_Date', 'Salary', 'DepartmentID'])
        df.to_csv(file, index=False)
        messagebox.showinfo('Success', 'Exported successfully')

def go_back():
    if messagebox.askyesno('Confirm', 'Do you want to return to Dashboard?'):
        root.destroy()
        import dashboard
        root.destroy()

def clock():
    now = time.strftime("%m/%d/%Y %H:%M:%S")
    datetimeLabel.config(text=now)
    datetimeLabel.after(1000, clock)

# GUI
root = ttkthemes.ThemedTk()
root.set_theme("radiance")
root.geometry("1080x700+0+0")
root.resizable(0, 0)
root.title("Faculty Management")

datetimeLabel = Label(root, font=("times new roman", 18))
datetimeLabel.place(x=10, y=10)
clock()

Label(root, text="Faculty Management", font=("Goudy Old Style", 30, 'bold')).place(x=320, y=0)

leftFrame = Frame(root)
leftFrame.place(x=70, y=100)

logo_img = PhotoImage(file='students1.png')
logoLabel = Label(leftFrame,image=logo_img)
logoLabel.grid(row=0,column=0)


# Faculty Buttons - Initially Disabled
addFacultyButton = ttk.Button(leftFrame, text='Add Faculty', width=25, state=DISABLED, command=lambda: toplevel_data('Add Faculty', 'Add', add_faculty))
addFacultyButton.grid(row=1, column=0, pady=10)

updateFacultyButton = ttk.Button(leftFrame, text='Update Faculty', width=25, state=DISABLED, command=lambda: toplevel_data('Update Details', 'Update', update_faculty))
updateFacultyButton.grid(row=2, column=0, pady=10)

deleteFacultyButton = ttk.Button(leftFrame, text='Delete Faculty', width=25, state=DISABLED, command=delete_faculty)
deleteFacultyButton.grid(row=3, column=0, pady=10)

showFacultyButton = ttk.Button(leftFrame, text='Show Faculty', width=25, state=DISABLED, command=show_faculty)
showFacultyButton.grid(row=4, column=0, pady=10)

# experienceButton = ttk.Button(leftFrame, text='Experience', width=25, state=DISABLED, command=faculty_experience)
# experienceButton.grid(row=5, column=0, pady=10)

assignButton = ttk.Button(leftFrame, text='Assigned Courses', width=25, state=DISABLED, command=assigned_courses)
assignButton.grid(row=6, column=0, pady=10)

assignCourseButton = ttk.Button(leftFrame, text='Assign Course', width=25, state=DISABLED, command=assign_course_popup)
assignCourseButton.grid(row=5, column=0, pady=10)

exportButton = ttk.Button(leftFrame, text='Export Data', width=25, state=DISABLED, command=export_faculty)
exportButton.grid(row=7, column=0, pady=10)


exitButton = ttk.Button(leftFrame, text='Exit', width=25, command=go_back)
exitButton.grid(row=8, column=0, pady=10)

# Enable buttons if DB connected
if db_config.is_connected:
    addFacultyButton.config(state=NORMAL)
    updateFacultyButton.config(state=NORMAL)
    deleteFacultyButton.config(state=NORMAL)
    showFacultyButton.config(state=NORMAL)
    assignButton.config(state=NORMAL)
    exportButton.config(state=NORMAL)
    assignCourseButton.config(state=NORMAL)

rightFrame = Frame(root)
rightFrame.place(x=350, y=100, width=700, height=600)

scrollX = Scrollbar(rightFrame, orient=HORIZONTAL)
scrollY = Scrollbar(rightFrame, orient=VERTICAL)

facultyTable = ttk.Treeview(
    rightFrame,
    columns=('FacultyID', 'Name', 'Email', 'Address', 'Gender', 'Joining_Date', 'Salary', 'DepartmentID'),
    xscrollcommand=scrollX.set,
    yscrollcommand=scrollY.set,
)

scrollX.config(command=facultyTable.xview)
scrollY.config(command=facultyTable.yview)

facultyTable.heading('FacultyID', text='Faculty ID')
facultyTable.heading('Name', text='Name')
facultyTable.heading('Email', text='Email')
facultyTable.heading('Address', text='Address')
facultyTable.heading('Gender', text='Gender')
facultyTable.heading('Joining_Date', text='Joining Date')
facultyTable.heading('Salary', text='Salary')
facultyTable.heading('DepartmentID', text='Department ID')
facultyTable.config(show='headings')

facultyTable.grid(row=0, column=0, sticky='nsew')
scrollX.grid(row=1, column=0, sticky='ew')
scrollY.grid(row=0, column=1, sticky='ns')

rightFrame.grid_rowconfigure(0, weight=1)
rightFrame.grid_columnconfigure(0, weight=1)

# GUI Part
experienceLabel = Label(root, text='', font=('Arial', 15, 'bold'), fg='blue')
experienceLabel.place(x=400, y=200)

deletedFacultyButton = ttk.Button(root,text='Deleted Faculty', width=25, command=open_deleted_faculty)
deletedFacultyButton.place(x=900,y=0)


root.mainloop()
