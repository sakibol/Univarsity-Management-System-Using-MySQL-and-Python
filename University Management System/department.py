from tkinter import *
import ttkthemes
from tkinter import ttk, messagebox, filedialog
import db_config
import pandas

# Add/Update form
def toplevel_data(title, button_name, command):
    global screen, departmentIDEntry, departmentNameEntry, headEntry
    screen = Toplevel()
    screen.title(title)
    screen.grab_set()
    screen.resizable(False, False)

    # Labels and Entries
    Label(screen, text='Department ID', font=('times new roman', 20, 'bold')).grid(row=0, column=0, padx=30, pady=10, sticky=W)
    departmentIDEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    departmentIDEntry.grid(row=0, column=1, padx=10, pady=10)

    Label(screen, text='Department Name', font=('times new roman', 20, 'bold')).grid(row=1, column=0, padx=30, pady=10, sticky=W)
    departmentNameEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    departmentNameEntry.grid(row=1, column=1, padx=10, pady=10)

    Label(screen, text='Head of Department', font=('times new roman', 20, 'bold')).grid(row=2, column=0, padx=30, pady=10, sticky=W)
    headEntry = Entry(screen, font=('times new roman', 20, 'bold'), width=20)
    headEntry.grid(row=2, column=1, padx=10, pady=10)

    Button(screen, text=button_name, font=('arial', 15, 'bold'), command=command).grid(row=3, columnspan=2, pady=20)

    if title == 'Update Department':
        selected = departmentTable.focus()
        data = departmentTable.item(selected)['values']
        if data:
            departmentIDEntry.insert(0, data[0])
            departmentNameEntry.insert(0, data[1])
            headEntry.insert(0, data[2])

# CRUD operations
def add_department():
    if departmentIDEntry.get() == '' or departmentNameEntry.get() == '' or headEntry.get() == '':
        messagebox.showerror('Error', 'All fields are required', parent=screen)
        return
    try:
        query = 'INSERT INTO Department VALUES (%s, %s, %s)'
        values = (int(departmentIDEntry.get()), departmentNameEntry.get(), headEntry.get())
        db_config.mycursor.execute(query, values)
        db_config.db_connection.commit()
        messagebox.showinfo('Success', 'Department added successfully', parent=screen)
        screen.destroy()
        show_departments()
    except Exception as e:
        messagebox.showerror('Error', f'{e}', parent=screen)

def update_department():
    query = 'UPDATE Department SET DepartmentName=%s, HeadofDepartment=%s WHERE DepartmentID=%s'
    values = (departmentNameEntry.get(), headEntry.get(), departmentIDEntry.get())
    db_config.mycursor.execute(query, values)
    db_config.db_connection.commit()
    messagebox.showinfo("Success", "Department updated successfully", parent=screen)
    screen.destroy()
    show_departments()

def delete_department():
    selected = departmentTable.focus()
    values = departmentTable.item(selected, 'values')
    if not values:
        return
    try:
        db_config.mycursor.execute('DELETE FROM Department WHERE DepartmentID=%s', (values[0],))
        db_config.db_connection.commit()
        messagebox.showinfo("Deleted", "Department deleted successfully")
        show_departments()
    except Exception as e:
        messagebox.showerror("Error", f"Cannot delete: {e}")

def show_departments():
    db_config.mycursor.execute('SELECT * FROM Department')
    rows = db_config.mycursor.fetchall()
    departmentTable.delete(*departmentTable.get_children())
    for row in rows:
        departmentTable.insert('', END, values=row)

def export_department():
    file = filedialog.asksaveasfilename(defaultextension='.csv')
    if file:
        data = [departmentTable.item(item)['values'] for item in departmentTable.get_children()]
        df = pandas.DataFrame(data, columns=['DepartmentID', 'DepartmentName', 'HeadofDepartment'])
        df.to_csv(file, index=False)
        messagebox.showinfo('Success', 'Exported successfully')

def open_deleted_department():
    root.destroy()
    import deleted_department




def go_back():
    root.destroy()
    import dashboard
    root.destroy()

# GUI
root = ttkthemes.ThemedTk()
root.set_theme("radiance")
root.geometry("1080x700+0+0")
root.resizable(0, 0)
root.title("Department Management")

Label(root, text="Department Management", font=("Goudy Old Style", 30, 'bold')).place(x=320, y=0)

leftFrame = Frame(root)
leftFrame.place(x=70, y=100)

logo_img = PhotoImage(file='students1.png')
logoLabel = Label(leftFrame, image=logo_img)
logoLabel.grid(row=0, column=0)

# Buttons
addButton = ttk.Button(leftFrame, text='Add Department', width=25, state=DISABLED,
                       command=lambda: toplevel_data('Add Department', 'Add', add_department))
addButton.grid(row=1, column=0, pady=10)

updateButton = ttk.Button(leftFrame, text='Update Department', width=25, state=DISABLED,
                          command=lambda: toplevel_data('Update Department', 'Update', update_department))
updateButton.grid(row=2, column=0, pady=10)

deleteButton = ttk.Button(leftFrame, text='Delete Department', width=25, state=DISABLED, command=delete_department)
deleteButton.grid(row=3, column=0, pady=10)

showButton = ttk.Button(leftFrame, text='Show Departments', width=25, state=DISABLED, command=show_departments)
showButton.grid(row=4, column=0, pady=10)

exportButton = ttk.Button(leftFrame, text='Export Data', width=25, state=DISABLED, command=export_department)
exportButton.grid(row=5, column=0, pady=10)

exitButton = ttk.Button(leftFrame, text='Exit', width=25, command=go_back)
exitButton.grid(row=6, column=0, pady=10)

# Enable if DB connected
if db_config.is_connected:
    addButton.config(state=NORMAL)
    updateButton.config(state=NORMAL)
    deleteButton.config(state=NORMAL)
    showButton.config(state=NORMAL)
    exportButton.config(state=NORMAL)

# Right Frame: Treeview
rightFrame = Frame(root)
rightFrame.place(x=350, y=100, width=700, height=600)

scrollX = Scrollbar(rightFrame, orient=HORIZONTAL)
scrollY = Scrollbar(rightFrame, orient=VERTICAL)

departmentTable = ttk.Treeview(
    rightFrame,
    columns=('DepartmentID', 'DepartmentName', 'HeadofDepartment'),
    xscrollcommand=scrollX.set,
    yscrollcommand=scrollY.set
)

scrollX.config(command=departmentTable.xview)
scrollY.config(command=departmentTable.yview)

departmentTable.heading('DepartmentID', text='Department ID')
departmentTable.heading('DepartmentName', text='Department Name')
departmentTable.heading('HeadofDepartment', text='Head of Department')
departmentTable.config(show='headings')

departmentTable.grid(row=0, column=0, sticky='nsew')
scrollX.grid(row=1, column=0, sticky='ew')
scrollY.grid(row=0, column=1, sticky='ns')

rightFrame.grid_rowconfigure(0, weight=1)
rightFrame.grid_columnconfigure(0, weight=1)

deletedDepartmentButton = ttk.Button(root,text='Deleted Departments', width=25, command=open_deleted_department)
deletedDepartmentButton.place(x=900,y=0)

root.mainloop()
