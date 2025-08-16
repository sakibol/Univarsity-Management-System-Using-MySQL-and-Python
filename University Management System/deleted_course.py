from tkinter import *
import ttkthemes
from tkinter import ttk
import db_config

def show_deleted_courses():
    db_config.mycursor.execute('SELECT * FROM DeletedCourse')
    rows = db_config.mycursor.fetchall()
    deletedCourseTable.delete(*deletedCourseTable.get_children())
    for row in rows:
        deletedCourseTable.insert('', END, values=row)

def back_to_course():
    deleted_course_root.destroy()
    import course
    window.destroy()

deleted_course_root = ttkthemes.ThemedTk()
deleted_course_root.set_theme("radiance")
deleted_course_root.title("Deleted Course Records")
deleted_course_root.geometry("1080x600+50+50")
deleted_course_root.resizable(False, False)

Label(deleted_course_root, text="Deleted Course Records", font=("Goudy Old Style", 28, 'bold')).pack(pady=20)

columns = ("delID", "CourseID", "CourseName", "Credits", "DeletedAt")
deletedCourseTable = ttk.Treeview(deleted_course_root, columns=columns, show='headings')

for col in columns:
    deletedCourseTable.heading(col, text=col)
    deletedCourseTable.column(col, width=150)

deletedCourseTable.pack(fill=BOTH, expand=True, padx=20, pady=10)

btn_frame = Frame(deleted_course_root)
btn_frame.pack(pady=10)

ttk.Button(btn_frame, text="Show Deleted Courses", command=show_deleted_courses).grid(row=0, column=0, padx=10)
ttk.Button(btn_frame, text="Back", command=back_to_course).grid(row=0, column=1, padx=10)

deleted_course_root.mainloop()
