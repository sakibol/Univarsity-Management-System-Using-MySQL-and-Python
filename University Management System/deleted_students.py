from tkinter import *
import ttkthemes
from tkinter import ttk, messagebox
import db_config

# Ensure database is connected
if not db_config.is_connected:
    db_config.connect()

# Function to return to main SMS window
def back_to_sms():
    deleted_root.destroy()
    import sms  # Replace 'sms' with the actual name of your main SMS script if different

# Function to display deleted student records
def show_deleted_students():
    query = "SELECT * FROM DeletedStudent"
    db_config.mycursor.execute(query)
    result = db_config.mycursor.fetchall()

    # Clear table first
    deleted_table.delete(*deleted_table.get_children())

    # Insert rows
    for row in result:
        deleted_table.insert('', END, values=row)

# GUI setup
deleted_root = ttkthemes.ThemedTk()
deleted_root.get_themes()
deleted_root.set_theme("radiance")

deleted_root.title("Deleted Students")
deleted_root.geometry("1000x500")
deleted_root.resizable(False, False)

# Heading
heading = Label(deleted_root, text="Deleted Students Records", font=('Goudy Old Style', 28, 'bold'))
heading.pack(pady=10)

# Treeview setup
columns = ("delID", "ID", "Name", "Department", "Email", "Address", "Gender", "DOB")
deleted_table = ttk.Treeview(deleted_root, columns=columns, show='headings')

for col in columns:
    deleted_table.heading(col, text=col)
    deleted_table.column(col, width=120)

deleted_table.pack(padx=10, pady=10, fill=BOTH, expand=True)

# Buttons
button_frame = Frame(deleted_root)
button_frame.pack(pady=10)

show_btn = ttk.Button(button_frame, text="Show Deleted Students", command=show_deleted_students)
show_btn.grid(row=0, column=0, padx=10)

back_btn = ttk.Button(button_frame, text="Back", command=back_to_sms)
back_btn.grid(row=0, column=1, padx=10)

# Main loop
deleted_root.mainloop()
