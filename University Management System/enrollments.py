# from tkinter import *
# import ttkthemes
# from tkinter import ttk, messagebox, filedialog
# import db_config
# import pandas
#
# def toplevel_data(title, button_name, command):
#     global screen, enrollmentIDEntry, studentIDEntry, courseIDEntry, gradeEntry
#     screen = Toplevel()
#     screen.title(title)
#     screen.grab_set()
#     screen.resizable(False, False)
#
#     Label(screen, text='Enrollment ID', font=('times new roman', 20, 'bold')).grid(row=0, column=0, padx=30, pady=10, sticky=W)
#     enrollmentIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
#     enrollmentIDEntry.grid(row=0, column=1, padx=10, pady=10)
#
#     Label(screen, text='Student ID', font=('times new roman', 20, 'bold')).grid(row=1, column=0, padx=30, pady=10, sticky=W)
#     studentIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
#     studentIDEntry.grid(row=1, column=1, padx=10, pady=10)
#
#     Label(screen, text='Course ID', font=('times new roman', 20, 'bold')).grid(row=2, column=0, padx=30, pady=10, sticky=W)
#     courseIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
#     courseIDEntry.grid(row=2, column=1, padx=10, pady=10)
#
#     Label(screen, text='Grade', font=('times new roman', 20, 'bold')).grid(row=3, column=0, padx=30, pady=10, sticky=W)
#     gradeEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
#     gradeEntry.grid(row=3, column=1, padx=10, pady=10)
#
#     Button(screen, text=button_name, font=('arial', 15, 'bold'), command=command).grid(row=4, columnspan=2, pady=20)
#
#     if title == 'Update Enrollment':
#         selected = enrollmentTable.focus()
#         data = enrollmentTable.item(selected)['values']
#         if data:
#             enrollmentIDEntry.insert(0, data[0])
#             studentIDEntry.insert(0, data[1])
#             courseIDEntry.insert(0, data[2])
#             gradeEntry.insert(0, data[3])
#
# def add_enrollment():
#     # Strip and collect data from entries
#     enrollment_id = enrollmentIDEntry.get().strip()
#     student_id = studentIDEntry.get().strip()
#     course_id = courseIDEntry.get().strip()
#     grade = gradeEntry.get().strip()
#
#
#     # Validate required fields
#     if not all([enrollment_id, student_id, course_id, grade]):
#         messagebox.showerror('Error', 'All fields are required', parent=screen)
#         return
#
#     try:
#         # Ensure enrollment ID is numeric
#         enrollment_id = int(enrollment_id)
#
#         # Create insert query
#         query = 'INSERT INTO Enrollment (EnrollmentID, StudentID, CourseID, Grade) VALUES (%s, %s, %s, %s)'
#         values = (enrollment_id, student_id, course_id, grade)
#         print("Inserting values:", values)  # Debug print
#
#         db_config.mycursor.execute(query, values)
#         db_config.db_connection.commit()
#         messagebox.showinfo('Success', 'Enrollment added successfully', parent=screen)
#         screen.destroy()
#         show_enrollments()
#     except ValueError:
#         messagebox.showerror('Error', 'Enrollment ID must be a number', parent=screen)
#     except Exception as e:
#         messagebox.showerror('Error', f'{e}', parent=screen)
#
#
# def update_enrollment():
#     # Strip and collect data from entries
#     enrollment_id = enrollmentIDEntry.get().strip()
#     student_id = studentIDEntry.get().strip()
#     course_id = courseIDEntry.get().strip()
#     grade = gradeEntry.get().strip()
#
#     # Validate required fields
#     if not all([enrollment_id, student_id, course_id, grade]):
#         messagebox.showerror('Error', 'All fields are required', parent=screen)
#         return
#
#     try:
#         # Ensure enrollment ID is numeric
#         enrollment_id = int(enrollment_id)
#
#         query = '''UPDATE Enrollment SET StudentID=%s, CourseID=%s, Grade=%s WHERE EnrollmentID=%s'''
#         values = (student_id, course_id, grade, enrollment_id)
#         print("Updating values:", values)  # Debug print
#
#         db_config.mycursor.execute(query, values)
#         db_config.db_connection.commit()
#         messagebox.showinfo("Success", "Enrollment updated successfully", parent=screen)
#         screen.destroy()
#         show_enrollments()
#     except ValueError:
#         messagebox.showerror('Error', 'Enrollment ID must be a number', parent=screen)
#     except Exception as e:
#         messagebox.showerror('Error', f'{e}', parent=screen)
#
#
# def remove_enrollment():
#     selected = enrollmentTable.focus()
#     values = enrollmentTable.item(selected, 'values')
#
#     if not values:
#         messagebox.showerror("Error", "Please select a row to delete")
#         return
#
#     try:
#         enrollment_id = int(values[0])
#         print(f"Attempting to delete EnrollmentID: {enrollment_id}")
#
#         confirm = messagebox.askyesno("Confirm", f"Are you sure you want to delete Enrollment ID {enrollment_id}?")
#         if not confirm:
#             return
#
#         db_config.mycursor.execute('DELETE FROM Enrollment WHERE EnrollmentID=%s', (enrollment_id,))
#         db_config.db_connection.commit()
#
#         messagebox.showinfo("Deleted", "Enrollment removed successfully")
#         show_enrollments()
#
#     except ValueError:
#         messagebox.showerror("Error", "Invalid Enrollment ID")
#     except Exception as e:
#         messagebox.showerror("Error", f"{e}")
#
#
# def show_enrollments():
#     db_config.mycursor.execute('SELECT * FROM Enrollment')
#     rows = db_config.mycursor.fetchall()
#     enrollmentTable.delete(*enrollmentTable.get_children())
#     for row in rows:
#         enrollmentTable.insert('', END, values=row)
#
# def show_not_enrolled():
#     db_config.mycursor.execute('''
#         SELECT ID, Name FROM Student
#         WHERE ID NOT IN (SELECT StudentID FROM Enrollment)
#     ''')
#     rows = db_config.mycursor.fetchall()
#     enrollmentTable.delete(*enrollmentTable.get_children())
#     for row in rows:
#         enrollmentTable.insert('', END, values=(row[0], row[1], '-', '-'))
#
# def export_enrollment():
#     file = filedialog.asksaveasfilename(defaultextension='.csv')
#     if file:
#         data = [enrollmentTable.item(item)['values'] for item in enrollmentTable.get_children()]
#         df = pandas.DataFrame(data, columns=['EnrollmentID', 'StudentID', 'CourseID', 'Grade'])
#         df.to_csv(file, index=False)
#         messagebox.showinfo('Success', 'Exported successfully')
#
# def open_deleted_enrollments():
#     root.destroy()
#     import deleted_enrollment
#
#
# def go_back():
#     root.destroy()
#     import dashboard
#     root.destroy()
#
# # GUI
# root = ttkthemes.ThemedTk()
# root.set_theme("radiance")
# root.geometry("1080x700+0+0")
# root.resizable(0, 0)
# root.title("Enrollment Management")
#
# Label(root, text="Enrollment Management", font=("Goudy Old Style", 30, 'bold')).place(x=320, y=0)
#
# leftFrame = Frame(root)
# leftFrame.place(x=70, y=100)
#
# logo_img = PhotoImage(file='students1.png')
# logoLabel = Label(leftFrame, image=logo_img)
# logoLabel.grid(row=0, column=0)
#
# # Buttons
# newButton = ttk.Button(leftFrame, text='New Enrollment', width=25, state=DISABLED,
#                        command=lambda: toplevel_data('Add Enrollment', 'Add', add_enrollment))
# newButton.grid(row=1, column=0, pady=10)
#
# updateButton = ttk.Button(leftFrame, text='Update Enrollment', width=25, state=DISABLED,
#                           command=lambda: toplevel_data('Update Enrollment', 'Update', update_enrollment))
# updateButton.grid(row=2, column=0, pady=10)
#
# removeButton = ttk.Button(leftFrame, text='Remove Enrollment', width=25, state=DISABLED, command=remove_enrollment)
# removeButton.grid(row=3, column=0, pady=10)
#
# showButton = ttk.Button(leftFrame, text='Enrolled Students', width=25, state=DISABLED, command=show_enrollments)
# showButton.grid(row=4, column=0, pady=10)
#
# notEnrolledButton = ttk.Button(leftFrame, text='Not Enrolled Students', width=25, state=DISABLED, command=show_not_enrolled)
# notEnrolledButton.grid(row=5, column=0, pady=10)
#
# exportButton = ttk.Button(leftFrame, text='Export Data', width=25, state=DISABLED, command=export_enrollment)
# exportButton.grid(row=6, column=0, pady=10)
#
# exitButton = ttk.Button(leftFrame, text='Exit', width=25, command=go_back)
# exitButton.grid(row=7, column=0, pady=10)
#
# # Enable buttons if DB connected
# if db_config.is_connected:
#     newButton.config(state=NORMAL)
#     updateButton.config(state=NORMAL)
#     removeButton.config(state=NORMAL)
#     showButton.config(state=NORMAL)
#     notEnrolledButton.config(state=NORMAL)
#     exportButton.config(state=NORMAL)
#
# # Right Frame: Table
# rightFrame = Frame(root)
# rightFrame.place(x=350, y=100, width=700, height=600)
#
# scrollX = Scrollbar(rightFrame, orient=HORIZONTAL)
# scrollY = Scrollbar(rightFrame, orient=VERTICAL)
#
# enrollmentTable = ttk.Treeview(
#     rightFrame,
#     columns=('EnrollmentID', 'StudentID', 'CourseID', 'Grade'),
#     xscrollcommand=scrollX.set,
#     yscrollcommand=scrollY.set
# )
#
# scrollX.config(command=enrollmentTable.xview)
# scrollY.config(command=enrollmentTable.yview)
#
# enrollmentTable.heading('EnrollmentID', text='Enrollment ID')
# enrollmentTable.heading('StudentID', text='Student ID')
# enrollmentTable.heading('CourseID', text='Course ID')
# enrollmentTable.heading('Grade', text='Grade')
# enrollmentTable.config(show='headings')
#
# enrollmentTable.grid(row=0, column=0, sticky='nsew')
# scrollX.grid(row=1, column=0, sticky='ew')
# scrollY.grid(row=0, column=1, sticky='ns')
#
# rightFrame.grid_rowconfigure(0, weight=1)
# rightFrame.grid_columnconfigure(0, weight=1)
#
# deletedEnrollmentButton = ttk.Button(root,text='Deleted Departments', width=25, command=open_deleted_enrollments)
# deletedEnrollmentButton.place(x=900,y=0)
#
# root.mainloop()


from tkinter import *
import ttkthemes
from tkinter import ttk, messagebox, filedialog
import db_config
import pandas

MAX_STUDENTID_LEN = 30
MAX_COURSEID_LEN = 30
MAX_GRADE_LEN = 2

def toplevel_data(title, button_name, command):
    global screen, enrollmentIDEntry, studentIDEntry, courseIDEntry, gradeEntry
    screen = Toplevel()
    screen.title(title)
    screen.grab_set()
    screen.resizable(False, False)

    Label(screen, text='Enrollment ID', font=('times new roman', 20, 'bold')).grid(row=0, column=0, padx=30, pady=10, sticky=W)
    enrollmentIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    enrollmentIDEntry.grid(row=0, column=1, padx=10, pady=10)

    Label(screen, text='Student ID', font=('times new roman', 20, 'bold')).grid(row=1, column=0, padx=30, pady=10, sticky=W)
    studentIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    studentIDEntry.grid(row=1, column=1, padx=10, pady=10)

    Label(screen, text='Course ID', font=('times new roman', 20, 'bold')).grid(row=2, column=0, padx=30, pady=10, sticky=W)
    courseIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    courseIDEntry.grid(row=2, column=1, padx=10, pady=10)

    Label(screen, text='Grade', font=('times new roman', 20, 'bold')).grid(row=3, column=0, padx=30, pady=10, sticky=W)
    gradeEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    gradeEntry.grid(row=3, column=1, padx=10, pady=10)

    Button(screen, text=button_name, font=('arial', 15, 'bold'), command=command).grid(row=4, columnspan=2, pady=20)

    if title == 'Update Enrollment':
        selected = enrollmentTable.focus()
        data = enrollmentTable.item(selected)['values']
        if data:
            enrollmentIDEntry.insert(0, data[0])
            studentIDEntry.insert(0, data[1])
            courseIDEntry.insert(0, data[2])
            gradeEntry.insert(0, data[3])


def validate_lengths(student_id, course_id, grade):
    if len(student_id) > MAX_STUDENTID_LEN:
        messagebox.showerror('Error', f'Student ID too long (max {MAX_STUDENTID_LEN} characters)', parent=screen)
        return False
    if len(course_id) > MAX_COURSEID_LEN:
        messagebox.showerror('Error', f'Course ID too long (max {MAX_COURSEID_LEN} characters)', parent=screen)
        return False
    if len(grade) > MAX_GRADE_LEN:
        messagebox.showerror('Error', f'Grade too long (max {MAX_GRADE_LEN} characters)', parent=screen)
        return False
    return True


def add_enrollment():
    enrollment_id = enrollmentIDEntry.get().strip()
    student_id = studentIDEntry.get().strip()
    course_id = courseIDEntry.get().strip()
    grade = gradeEntry.get().strip()

    if not all([enrollment_id, student_id, course_id, grade]):
        messagebox.showerror('Error', 'All fields are required', parent=screen)
        return

    if not validate_lengths(student_id, course_id, grade):
        return

    try:
        enrollment_id = int(enrollment_id)

        print(f"Trying to insert: EnrollmentID={enrollment_id}, StudentID='{student_id}' (len={len(student_id)}), CourseID='{course_id}' (len={len(course_id)}), Grade='{grade}' (len={len(grade)})")

        query = 'INSERT INTO Enrollment (EnrollmentID, StudentID, CourseID, Grade) VALUES (%s, %s, %s, %s)'
        values = (enrollment_id, student_id, course_id, grade)

        db_config.mycursor.execute(query, values)
        db_config.db_connection.commit()
        messagebox.showinfo('Success', 'Enrollment added successfully', parent=screen)
        screen.destroy()
        show_enrollments()

    except ValueError:
        messagebox.showerror('Error', 'Enrollment ID must be a number', parent=screen)
    except Exception as e:
        messagebox.showerror('Error', f'{e}', parent=screen)


def update_enrollment():
    enrollment_id = enrollmentIDEntry.get().strip()
    student_id = studentIDEntry.get().strip()
    course_id = courseIDEntry.get().strip()
    grade = gradeEntry.get().strip()

    if not all([enrollment_id, student_id, course_id, grade]):
        messagebox.showerror('Error', 'All fields are required', parent=screen)
        return

    if not validate_lengths(student_id, course_id, grade):
        return

    try:
        enrollment_id = int(enrollment_id)

        print(f"Trying to update: EnrollmentID={enrollment_id}, StudentID='{student_id}' (len={len(student_id)}), CourseID='{course_id}' (len={len(course_id)}), Grade='{grade}' (len={len(grade)})")

        query = '''UPDATE Enrollment SET StudentID=%s, CourseID=%s, Grade=%s WHERE EnrollmentID=%s'''
        values = (student_id, course_id, grade, enrollment_id)

        db_config.mycursor.execute(query, values)
        db_config.db_connection.commit()
        messagebox.showinfo("Success", "Enrollment updated successfully", parent=screen)
        screen.destroy()
        show_enrollments()
    except ValueError:
        messagebox.showerror('Error', 'Enrollment ID must be a number', parent=screen)
    except Exception as e:
        messagebox.showerror('Error', f'{e}', parent=screen)


def remove_enrollment():
    selected = enrollmentTable.focus()
    values = enrollmentTable.item(selected, 'values')

    if not values:
        messagebox.showerror("Error", "Please select a row to delete")
        return

    try:
        enrollment_id = int(values[0])
        print(f"Attempting to delete EnrollmentID: {enrollment_id}")

        confirm = messagebox.askyesno("Confirm", f"Are you sure you want to delete Enrollment ID {enrollment_id}?")
        if not confirm:
            return

        db_config.mycursor.execute('DELETE FROM Enrollment WHERE EnrollmentID=%s', (enrollment_id,))
        db_config.db_connection.commit()

        messagebox.showinfo("Deleted", "Enrollment removed successfully")
        show_enrollments()

    except ValueError:
        messagebox.showerror("Error", "Invalid Enrollment ID")
    except Exception as e:
        messagebox.showerror("Error", f"{e}")


def show_enrollments():
    db_config.mycursor.execute('SELECT * FROM Enrollment')
    rows = db_config.mycursor.fetchall()
    enrollmentTable.delete(*enrollmentTable.get_children())
    for row in rows:
        enrollmentTable.insert('', END, values=row)


def show_not_enrolled():
    db_config.mycursor.execute('''
        SELECT ID, Name FROM Student 
        WHERE ID NOT IN (SELECT StudentID FROM Enrollment)
    ''')
    rows = db_config.mycursor.fetchall()
    enrollmentTable.delete(*enrollmentTable.get_children())
    for row in rows:
        enrollmentTable.insert('', END, values=(row[0], row[1], '-', '-'))


def export_enrollment():
    file = filedialog.asksaveasfilename(defaultextension='.csv')
    if file:
        data = [enrollmentTable.item(item)['values'] for item in enrollmentTable.get_children()]
        df = pandas.DataFrame(data, columns=['EnrollmentID', 'StudentID', 'CourseID', 'Grade'])
        df.to_csv(file, index=False)
        messagebox.showinfo('Success', 'Exported successfully')


def open_deleted_enrollments():
    root.destroy()
    import deleted_enrollment


def go_back():
    root.destroy()
    import dashboard


# GUI
root = ttkthemes.ThemedTk()
root.set_theme("radiance")
root.geometry("1080x700+0+0")
root.resizable(0, 0)
root.title("Enrollment Management")

Label(root, text="Enrollment Management", font=("Goudy Old Style", 30, 'bold')).place(x=320, y=0)

leftFrame = Frame(root)
leftFrame.place(x=70, y=100)

logo_img = PhotoImage(file='students1.png')
logoLabel = Label(leftFrame, image=logo_img)
logoLabel.grid(row=0, column=0)

# Buttons
newButton = ttk.Button(leftFrame, text='New Enrollment', width=25,
                       command=lambda: toplevel_data('Add Enrollment', 'Add', add_enrollment))
newButton.grid(row=1, column=0, pady=10)

updateButton = ttk.Button(leftFrame, text='Update Enrollment', width=25,
                          command=lambda: toplevel_data('Update Enrollment', 'Update', update_enrollment))
updateButton.grid(row=2, column=0, pady=10)

removeButton = ttk.Button(leftFrame, text='Remove Enrollment', width=25, command=remove_enrollment)
removeButton.grid(row=3, column=0, pady=10)

showButton = ttk.Button(leftFrame, text='Enrolled Students', width=25, command=show_enrollments)
showButton.grid(row=4, column=0, pady=10)

notEnrolledButton = ttk.Button(leftFrame, text='Not Enrolled Students', width=25, command=show_not_enrolled)
notEnrolledButton.grid(row=5, column=0, pady=10)

exportButton = ttk.Button(leftFrame, text='Export Data', width=25, command=export_enrollment)
exportButton.grid(row=6, column=0, pady=10)

exitButton = ttk.Button(leftFrame, text='Exit', width=25, command=go_back)
exitButton.grid(row=7, column=0, pady=10)

# Enable buttons if DB connected
if db_config.is_connected:
    newButton.config(state=NORMAL)
    updateButton.config(state=NORMAL)
    removeButton.config(state=NORMAL)
    showButton.config(state=NORMAL)
    notEnrolledButton.config(state=NORMAL)
    exportButton.config(state=NORMAL)

# Right Frame: Table
rightFrame = Frame(root)
rightFrame.place(x=350, y=100, width=700, height=600)

scrollX = Scrollbar(rightFrame, orient=HORIZONTAL)
scrollY = Scrollbar(rightFrame, orient=VERTICAL)

enrollmentTable = ttk.Treeview(
    rightFrame,
    columns=('EnrollmentID', 'StudentID', 'CourseID', 'Grade'),
    xscrollcommand=scrollX.set,
    yscrollcommand=scrollY.set
)

scrollX.config(command=enrollmentTable.xview)
scrollY.config(command=enrollmentTable.yview)

enrollmentTable.heading('EnrollmentID', text='Enrollment ID')
enrollmentTable.heading('StudentID', text='Student ID')
enrollmentTable.heading('CourseID', text='Course ID')
enrollmentTable.heading('Grade', text='Grade')
enrollmentTable.config(show='headings')

enrollmentTable.grid(row=0, column=0, sticky='nsew')
scrollX.grid(row=1, column=0, sticky='ew')
scrollY.grid(row=0, column=1, sticky='ns')

rightFrame.grid_rowconfigure(0, weight=1)
rightFrame.grid_columnconfigure(0, weight=1)

deletedEnrollmentButton = ttk.Button(root,text='Deleted Enrollments', width=25, command=open_deleted_enrollments)
deletedEnrollmentButton.place(x=900,y=0)

root.mainloop()
