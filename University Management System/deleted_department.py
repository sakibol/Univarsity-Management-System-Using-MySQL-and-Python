from tkinter import *
import ttkthemes
from tkinter import ttk
import db_config

if not db_config.is_connected:
    db_config.connect()

def show_deleted_department():
    db_config.mycursor.execute("SELECT * FROM DeletedDepartment")
    rows = db_config.mycursor.fetchall()
    deletedTable.delete(*deletedTable.get_children())
    for row in rows:
        deletedTable.insert('', END, values=row)

def back_to_department():
    deleted_root.destroy()
    import department  # Ensure this imports your main Department module

deleted_root = ttkthemes.ThemedTk()
deleted_root.set_theme("radiance")
deleted_root.title("Deleted Departments")
deleted_root.geometry("1080x600+50+50")
deleted_root.resizable(False, False)

Label(deleted_root, text="Deleted Department Records", font=("Goudy Old Style", 28, 'bold')).pack(pady=20)

columns = ("delID", "DepartmentID", "DepartmentName", "HeadOfDepartment", "DeletedAt")
deletedTable = ttk.Treeview(deleted_root, columns=columns, show='headings')

for col in columns:
    deletedTable.heading(col, text=col)
    deletedTable.column(col, width=150)

deletedTable.pack(fill=BOTH, expand=True, padx=20, pady=10)

btn_frame = Frame(deleted_root)
btn_frame.pack(pady=10)

ttk.Button(btn_frame, text="Show Deleted Departments", command=show_deleted_department).grid(row=0, column=0, padx=10)
ttk.Button(btn_frame, text="Back", command=back_to_department).grid(row=0, column=1, padx=10)

deleted_root.mainloop()
