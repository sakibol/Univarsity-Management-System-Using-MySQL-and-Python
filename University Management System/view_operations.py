from tkinter import *
from tkinter import ttk, messagebox
import ttkthemes
import db_config

# Ensure DB is connected
if not db_config.is_connected:
    db_config.connect()

# Views to display and corresponding SQL queries
# view_queries = {
#     'Student Details with Courses': 'SELECT * FROM view_student_course_details',
#     'Faculty Details with Department': 'SELECT * FROM view_faculty_department',
#     'Deleted Records Summary': 'SELECT * FROM view_deleted_summary',
#     'Student Grades Per Department': 'SELECT * FROM view_student_grades_per_dept',
#     'Faculty Course Load': 'SELECT * FROM view_faculty_course_load',
#     'Department-wise & Gender-wise Student Summary': 'SELECT * FROM view_department_gender_summary',
# }

view_queries = {
    'Student Details with Courses': 'SELECT * FROM view_student_course_details',
    'Faculty Details with Department': 'SELECT * FROM view_faculty_department',
    'Deleted Records Summary': 'SELECT * FROM view_deleted_summary',
    'Student Grades Per Department': 'SELECT * FROM view_student_grades_per_dept',
    'Faculty Course Load': 'SELECT * FROM view_faculty_course_load',
    'Department-wise & Gender-wise Student Summary': 'SELECT * FROM view_department_gender_summary',
    'Faculty Experience with Department': 'SELECT * FROM FacultyExperienceWithDept'  # 👈 NEW VIEW HERE
}




def fetch_and_show_data(view_name):
    if view_name not in view_queries:
        messagebox.showerror("Error", "Invalid view selected")
        return

    query = view_queries[view_name]

    try:
        db_config.mycursor.execute(query)
        rows = db_config.mycursor.fetchall()
        columns = [col[0] for col in db_config.mycursor.description]

        # Clear previous table
        dataTable.delete(*dataTable.get_children())

        # Remove all old columns
        dataTable["columns"] = columns
        dataTable["show"] = "headings"  # hide default empty column

        # Rebuild headings
        for col in columns:
            dataTable.heading(col, text=col)
            dataTable.column(col, anchor=CENTER, width=120)

        # Insert rows
        for row in rows:
            dataTable.insert('', END, values=row)

    except Exception as e:
        messagebox.showerror("Query Error", f"Failed to fetch data: {e}")


def on_view_select(event=None):
    selected = viewCombo.get()
    fetch_and_show_data(selected)


def go_back_to_dashboard():
    root.destroy()
    import dashboard


# GUI Setup
root = ttkthemes.ThemedTk()
root.set_theme("radiance")
root.geometry("1000x600+200+100")
root.title("View Operations")

titleLabel = Label(root, text="University View Operations", font=('Goudy Old Style', 25, 'bold'), fg='navy')
titleLabel.pack(pady=20)

viewCombo = ttk.Combobox(
    root,
    values=list(view_queries.keys()),
    state='readonly',
    font=('Goudy Old Style', 14),
    width=40
)
viewCombo.set("Choose a View")
viewCombo.pack(pady=10)
viewCombo.bind("<<ComboboxSelected>>", on_view_select)

# Frame for table
frame = Frame(root)
frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

scrollX = Scrollbar(frame, orient=HORIZONTAL)
scrollY = Scrollbar(frame, orient=VERTICAL)

dataTable = ttk.Treeview(frame, xscrollcommand=scrollX.set, yscrollcommand=scrollY.set)
scrollX.config(command=dataTable.xview)
scrollY.config(command=dataTable.yview)

scrollX.pack(side=BOTTOM, fill=X)
scrollY.pack(side=RIGHT, fill=Y)
dataTable.pack(fill=BOTH, expand=True)

# Back Button
backButton = ttk.Button(root, text="Return to Dashboard", command=go_back_to_dashboard)
backButton.pack(pady=15)



root.mainloop()