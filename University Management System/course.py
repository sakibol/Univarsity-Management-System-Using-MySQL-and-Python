from tkinter import *
import ttkthemes
from tkinter import ttk, messagebox, filedialog
import pandas
import db_config
import subprocess

# --------- Functions -----------

def toplevel_data(title, button_name, command):
    global screen, courseIDEntry, courseNameEntry, creditsEntry
    screen = Toplevel()
    screen.title(title)
    screen.grab_set()
    screen.resizable(False, False)

    courseIDLabel = Label(screen, text='Course ID', font=('times new roman', 20, 'bold'))
    courseIDLabel.grid(row=0, column=0, padx=30, pady=15, sticky=W)
    courseIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    courseIDEntry.grid(row=0, column=1, padx=10, pady=15)

    courseNameLabel = Label(screen, text='Course Name', font=('times new roman', 20, 'bold'))
    courseNameLabel.grid(row=1, column=0, padx=30, pady=15, sticky=W)
    courseNameEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    courseNameEntry.grid(row=1, column=1, padx=10, pady=15)

    creditsLabel = Label(screen, text='Credits', font=('times new roman', 20, 'bold'))
    creditsLabel.grid(row=2, column=0, padx=30, pady=15, sticky=W)
    creditsEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    creditsEntry.grid(row=2, column=1, padx=10, pady=15)

    Button(screen, text=button_name, command=command).grid(row=3, columnspan=2, padx=10, pady=15)

    if title == 'Update Course':
        selected = courseTable.focus()
        content = courseTable.item(selected)
        data = content['values']
        if data:
            courseIDEntry.insert(0, data[0])
            courseNameEntry.insert(0, data[1])
            creditsEntry.insert(0, data[2])
            courseIDEntry.config(state=DISABLED)  # Do not allow CourseID update

def add_course():
    if courseIDEntry.get() == '' or courseNameEntry.get() == '' or creditsEntry.get() == '':
        messagebox.showerror('Error', 'Please fill all fields', parent=screen)
        return
    try:
        credits_val = int(creditsEntry.get())
    except ValueError:
        messagebox.showerror('Error', 'Credits must be an integer', parent=screen)
        return

    query = 'INSERT INTO Course (CourseID, CourseName, Credits) VALUES (%s, %s, %s)'
    values = (courseIDEntry.get(), courseNameEntry.get(), credits_val)

    try:
        db_config.mycursor.execute(query, values)
        db_config.db_connection.commit()
        messagebox.showinfo('Success', 'Course added successfully', parent=screen)
        screen.destroy()
        show_course()
    except Exception as e:
        messagebox.showerror('Error', f'Failed to add course: {e}', parent=screen)

def show_course():
    query = 'SELECT * FROM Course'
    db_config.mycursor.execute(query)
    rows = db_config.mycursor.fetchall()
    courseTable.delete(*courseTable.get_children())
    for row in rows:
        courseTable.insert('', END, values=row)

def delete_course():
    selected = courseTable.focus()
    if not selected:
        messagebox.showerror('Error', 'Please select a course to delete')
        return
    content = courseTable.item(selected)
    course_id = content['values'][0]

    if messagebox.askyesno('Confirm Delete', f'Do you want to delete Course ID {course_id}?'):
        try:
            query = 'DELETE FROM Course WHERE CourseID=%s'
            db_config.mycursor.execute(query, (course_id,))
            db_config.db_connection.commit()
            messagebox.showinfo('Deleted', 'Course deleted successfully')
            show_course()
        except Exception as e:
            messagebox.showerror('Error', f'Failed to delete course: {e}')

def update_course():
    if courseNameEntry.get() == '' or creditsEntry.get() == '':
        messagebox.showerror('Error', 'Please fill all fields', parent=screen)
        return
    try:
        credits_val = int(creditsEntry.get())
    except ValueError:
        messagebox.showerror('Error', 'Credits must be an integer', parent=screen)
        return

    query = 'UPDATE Course SET CourseName=%s, Credits=%s WHERE CourseID=%s'
    values = (courseNameEntry.get(), credits_val, courseIDEntry.get())

    try:
        db_config.mycursor.execute(query, values)
        db_config.db_connection.commit()
        messagebox.showinfo('Success', 'Course updated successfully', parent=screen)
        screen.destroy()
        show_course()
    except Exception as e:
        messagebox.showerror('Error', f'Failed to update course: {e}', parent=screen)

def export_data():
    url = filedialog.asksaveasfilename(defaultextension='.csv')
    if not url:
        return
    data = []
    for item in courseTable.get_children():
        content = courseTable.item(item)['values']
        data.append(content)
    df = pandas.DataFrame(data, columns=['CourseID', 'CourseName', 'Credits'])
    df.to_csv(url, index=False)
    messagebox.showinfo('Success', 'Data exported successfully.')

def assigned_to_faculty():
    # Courses that are assigned to faculty (join Teacher and Course)
    query = '''
    SELECT DISTINCT c.CourseID, c.CourseName, c.Credits
    FROM Course c
    JOIN Teacher t ON c.CourseID = t.CourseID
    '''
    db_config.mycursor.execute(query)
    rows = db_config.mycursor.fetchall()
    courseTable.delete(*courseTable.get_children())
    for row in rows:
        courseTable.insert('', END, values=row)

def not_assigned_to_faculty():
    # Courses not assigned to any faculty (CourseID NOT IN Teacher)
    query = '''
    SELECT c.CourseID, c.CourseName, c.Credits
    FROM Course c
    WHERE c.CourseID NOT IN (SELECT DISTINCT CourseID FROM Teacher)
    '''
    db_config.mycursor.execute(query)
    rows = db_config.mycursor.fetchall()
    courseTable.delete(*courseTable.get_children())
    for row in rows:
        courseTable.insert('', END, values=row)

def open_deleted_course():
    root.destroy()
    import deleted_course


def iexit():
    if messagebox.askyesno('Confirm', 'Do you want to return to Dashboard?'):
        root.destroy()
        import dashboard
        root.destroy()

# --------- GUI -----------

root = ttkthemes.ThemedTk()
root.get_themes()
root.set_theme("radiance")

root.geometry('1080x700+0+0')
root.resizable(0, 0)
root.title('Course Management System')

headingLabel = Label(root, text='Course Management', font=('Goudy Old Style', 35, 'bold'), width=22)
headingLabel.place(x=300, y=0)

leftFrame = Frame(root)
leftFrame.place(x=70, y=100)

addCourseButton = ttk.Button(leftFrame, text='Add Course', width=25, command=lambda: toplevel_data('Add Course', 'Add', add_course))
addCourseButton.grid(row=0, column=0, pady=10)

showCourseButton = ttk.Button(leftFrame, text='Show Course', width=25, command=show_course)
showCourseButton.grid(row=1, column=0, pady=10)

assignedFacultyButton = ttk.Button(leftFrame, text='Assigned to Faculty', width=25, command=assigned_to_faculty)
assignedFacultyButton.grid(row=2, column=0, pady=10)

notAssignedFacultyButton = ttk.Button(leftFrame, text='Not Assigned to Faculty', width=25, command=not_assigned_to_faculty)
notAssignedFacultyButton.grid(row=3, column=0, pady=10)

deleteCourseButton = ttk.Button(leftFrame, text='Delete Course', width=25, command=delete_course)
deleteCourseButton.grid(row=4, column=0, pady=10)

updateCourseButton = ttk.Button(leftFrame, text='Update Course', width=25, command=lambda: toplevel_data('Update Course', 'Update', update_course))
updateCourseButton.grid(row=5, column=0, pady=10)

exportCourseButton = ttk.Button(leftFrame, text='Export', width=25, command=export_data)
exportCourseButton.grid(row=6, column=0, pady=10)

exitCourseButton = ttk.Button(leftFrame, text='Exit', width=25, command=iexit)
exitCourseButton.grid(row=7, column=0, pady=10)

rightFrame = Frame(root)
rightFrame.place(x=350, y=100, width=720, height=600)

tableFrame = Frame(rightFrame)
tableFrame.pack(fill=BOTH, expand=True)

scrollbarX = Scrollbar(tableFrame, orient=HORIZONTAL)
scrollbarY = Scrollbar(tableFrame, orient=VERTICAL)

courseTable = ttk.Treeview(
    tableFrame,
    columns=('CourseID', 'CourseName', 'Credits'),
    xscrollcommand=scrollbarX.set,
    yscrollcommand=scrollbarY.set
)

scrollbarX.config(command=courseTable.xview)
scrollbarY.config(command=courseTable.yview)

courseTable.heading('CourseID', text='Course ID')
courseTable.heading('CourseName', text='Course Name')
courseTable.heading('Credits', text='Credits')
courseTable.config(show='headings')

courseTable.grid(row=0, column=0, sticky='nsew')
scrollbarY.grid(row=0, column=1, sticky='ns')
scrollbarX.grid(row=1, column=0, sticky='ew')

tableFrame.grid_rowconfigure(0, weight=1)
tableFrame.grid_columnconfigure(0, weight=1)

deletedCoursetButton = ttk.Button(root,text='Deleted Courses', width=25, command=open_deleted_course)
deletedCoursetButton.place(x=900,y=0)

root.mainloop()
