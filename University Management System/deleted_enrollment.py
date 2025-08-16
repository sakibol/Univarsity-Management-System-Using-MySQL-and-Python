from tkinter import *
import ttkthemes
from tkinter import ttk
import db_config

def show_deleted_enrollments():
    db_config.mycursor.execute('SELECT * FROM DeletedEnrollment')
    rows = db_config.mycursor.fetchall()
    deletedEnrollmentTable.delete(*deletedEnrollmentTable.get_children())
    for row in rows:
        deletedEnrollmentTable.insert('', END, values=row)


def back_to_enrollment():
    deleted_root.destroy()
    import enrollments

deleted_root = ttkthemes.ThemedTk()
deleted_root.set_theme("radiance")
deleted_root.title("Deleted Enrollment Records")
deleted_root.geometry("1080x600+50+50")
deleted_root.resizable(False, False)

Label(deleted_root, text="Deleted Enrollment Records", font=("Goudy Old Style", 28, 'bold')).pack(pady=20)

columns = ("delID", "EnrollmentID", "StudentID", "CourseID", "Grade", "DeletedAt")
deletedEnrollmentTable = ttk.Treeview(deleted_root, columns=columns, show='headings')

for col in columns:
    deletedEnrollmentTable.heading(col, text=col)
    deletedEnrollmentTable.column(col, width=150)

deletedEnrollmentTable.pack(fill=BOTH, expand=True, padx=20, pady=10)

btn_frame = Frame(deleted_root)
btn_frame.pack(pady=10)

ttk.Button(btn_frame, text="Show Deleted Enrollments", command=show_deleted_enrollments).grid(row=0, column=0, padx=10)
ttk.Button(btn_frame, text="Back", command=back_to_enrollment).grid(row=0, column=1, padx=10)

deleted_root.mainloop()
