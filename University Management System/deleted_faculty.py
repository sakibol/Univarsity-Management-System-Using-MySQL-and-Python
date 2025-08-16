from tkinter import *
import ttkthemes
from tkinter import ttk, messagebox
import db_config

if not db_config.is_connected:
    db_config.connect()

def show_deleted_faculty():
    query = "SELECT * FROM DeletedFaculty"
    db_config.mycursor.execute(query)
    rows = db_config.mycursor.fetchall()
    deletedTable.delete(*deletedTable.get_children())
    for row in rows:
        deletedTable.insert('', END, values=row)

def back_to_ems():
    root.destroy()
    import ems  # Replace with actual EMS filename (without .py if needed)

# GUI
root = ttkthemes.ThemedTk()
root.set_theme("radiance")
root.title("Deleted Faculty")
root.geometry("1080x600+100+50")
root.resizable(False, False)

# Header
Label(root, text="Deleted Faculty Records", font=("Goudy Old Style", 30, 'bold')).pack(pady=20)

# Treeview
columns = ("delID", "FacultyID", "Name", "Email", "Address", "Gender", "Joining_Date", "Salary", "DepartmentID")
deletedTable = ttk.Treeview(root, columns=columns, show='headings')

for col in columns:
    deletedTable.heading(col, text=col)
    deletedTable.column(col, width=120)

deletedTable.pack(padx=20, pady=10, fill=BOTH, expand=True)

# Buttons
btn_frame = Frame(root)
btn_frame.pack(pady=10)

show_btn = ttk.Button(btn_frame, text="Show Deleted Faculty", command=show_deleted_faculty)
show_btn.grid(row=0, column=0, padx=10)

back_btn = ttk.Button(btn_frame, text="Back", command=back_to_ems)
back_btn.grid(row=0, column=1, padx=10)

root.mainloop()
