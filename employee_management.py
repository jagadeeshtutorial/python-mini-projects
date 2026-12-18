import customtkinter as ctk
from tkinter import ttk, messagebox
import mysql.connector

# ---------------- APP SETTINGS ---------------- #

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------------- MYSQL CONNECTION ---------------- #

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Hello@123",
    database="employeedb"
)

cursor = conn.cursor()

# ---------------- FUNCTIONS ---------------- #

def clear_fields():

    empid_entry.delete(0, "end")
    name_entry.delete(0, "end")
    salary_entry.delete(0, "end")
    place_entry.delete(0, "end")
    dept_entry.set("Select Department")

# ---------------- SAVE EMPLOYEE ---------------- #

def save_employee():

    try:

        emp_id = empid_entry.get()
        name = name_entry.get()
        salary = salary_entry.get()
        place = place_entry.get()
        department = dept_entry.get()

        if (
            emp_id == "" or
            name == "" or
            salary == "" or
            place == "" or
            department == "Select Department"
        ):

            messagebox.showerror(
                "Error",
                "All fields are required"
            )

            return

        sql = """
        INSERT INTO employees
        (emp_id, name, salary, place, department)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            int(emp_id),
            name,
            float(salary),
            place,
            department
        )

        cursor.execute(sql, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Employee Saved Successfully"
        )

        clear_fields()
        view_employees()

    except mysql.connector.IntegrityError:

        messagebox.showerror(
            "Error",
            "Employee ID already exists"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# ---------------- UPDATE EMPLOYEE ---------------- #

def update_employee():

    try:

        emp_id = empid_entry.get()
        name = name_entry.get()
        salary = salary_entry.get()
        place = place_entry.get()
        department = dept_entry.get()

        if (
            emp_id == "" or
            name == "" or
            salary == "" or
            place == "" or
            department == "Select Department"
        ):

            messagebox.showerror(
                "Error",
                "Please fill all fields"
            )

            return

        sql = """
        UPDATE employees
        SET
            name=%s,
            salary=%s,
            place=%s,
            department=%s
        WHERE emp_id=%s
        """

        values = (
            name,
            float(salary),
            place,
            department,
            int(emp_id)
        )

        cursor.execute(sql, values)

        conn.commit()

        if cursor.rowcount == 0:

            messagebox.showwarning(
                "Not Found",
                "Employee ID not found"
            )

        else:

            messagebox.showinfo(
                "Success",
                "Employee Updated Successfully"
            )

        clear_fields()

        view_employees()

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# ---------------- DELETE EMPLOYEE ---------------- #

def delete_employee():

    try:

        emp_id = empid_entry.get()

        if emp_id == "":

            messagebox.showerror(
                "Error",
                "Enter Employee ID"
            )

            return

        sql = "DELETE FROM employees WHERE emp_id=%s"

        values = (
            int(emp_id),
        )

        cursor.execute(sql, values)

        conn.commit()

        if cursor.rowcount == 0:

            messagebox.showwarning(
                "Not Found",
                "Employee ID not found"
            )

        else:

            messagebox.showinfo(
                "Success",
                "Employee Deleted Successfully"
            )

        clear_fields()

        view_employees()

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# ---------------- VIEW EMPLOYEES ---------------- #

def view_employees():

    for row in employee_table.get_children():
        employee_table.delete(row)

    cursor.execute("SELECT * FROM employees")

    rows = cursor.fetchall()

    for row in rows:
        employee_table.insert("", "end", values=row)

# ---------------- SELECT RECORD ---------------- #

def select_record(event):

    selected = employee_table.focus()

    values = employee_table.item(selected, "values")

    if values:

        clear_fields()

        empid_entry.insert(0, values[0])
        name_entry.insert(0, values[1])
        salary_entry.insert(0, values[2])
        place_entry.insert(0, values[3])
        dept_entry.set(values[4])

# ---------------- MAIN WINDOW ---------------- #

root = ctk.CTk()

root.title("Employee Management System")

root.state("zoomed")

# ---------------- LEFT SIDEBAR ---------------- #

sidebar = ctk.CTkFrame(
    root,
    width=300,
    fg_color="#081120",
    corner_radius=0
)

sidebar.pack(side="left", fill="y")

# ---------------- LOGO ---------------- #

logo = ctk.CTkLabel(
    sidebar,
    text="EMS",
    font=("Poppins", 42, "bold"),
    text_color="#00BFFF"
)

logo.pack(pady=(30, 10))

# ---------------- TITLE ---------------- #

system_title = ctk.CTkLabel(
    sidebar,
    text="EMPLOYEE MANAGEMENT SYSTEM",
    wraplength=220,
    font=("Poppins", 20, "bold")
)

system_title.pack(pady=10)

# ---------------- MENU BUTTONS ---------------- #

menu_buttons = [
    "Dashboard",
    "Add Employee",
    "View Employees",
    "Reports",
    "Settings",
    "Logout"
]

for text in menu_buttons:

    btn = ctk.CTkButton(
        sidebar,
        text=text,
        width=240,
        height=50,
        corner_radius=15,
        font=("Poppins", 16, "bold"),
        fg_color="#1E3A8A" if text == "Dashboard" else "#111827",
        hover_color="#2563EB"
    )

    btn.pack(pady=10)

# ---------------- RIGHT MAIN AREA ---------------- #

main_area = ctk.CTkFrame(
    root,
    fg_color="#020617",
    corner_radius=0
)

main_area.pack(side="right", fill="both", expand=True)

# ---------------- HEADER ---------------- #

header = ctk.CTkFrame(
    main_area,
    height=80,
    fg_color="#081120",
    corner_radius=15
)

header.pack(fill="x", padx=20, pady=15)

header_title = ctk.CTkLabel(
    header,
    text="Employee Management System",
    font=("Poppins", 34, "bold")
)

header_title.pack(side="left", padx=25, pady=20)

admin_label = ctk.CTkLabel(
    header,
    text="Admin",
    font=("Poppins", 20, "bold")
)

admin_label.pack(side="right", padx=25)

# ---------------- TOP SECTION ---------------- #

content_frame = ctk.CTkFrame(
    main_area,
    fg_color="transparent"
)

content_frame.pack(fill="x", padx=20)

# ---------------- FORM FRAME ---------------- #

form_frame = ctk.CTkFrame(
    content_frame,
    width=1000,
    height=330,
    fg_color="#02152B",
    border_width=1,
    border_color="#00BFFF",
    corner_radius=20
)

form_frame.pack(side="left", padx=(0, 15), fill="both", expand=True)

form_title = ctk.CTkLabel(
    form_frame,
    text="Employee Information",
    font=("Poppins", 28, "bold"),
    text_color="#00BFFF"
)

form_title.pack(anchor="w", padx=25, pady=20)

# ---------------- INPUT GRID ---------------- #

input_frame = ctk.CTkFrame(
    form_frame,
    fg_color="transparent"
)

input_frame.pack(padx=20, pady=10)

# EMPLOYEE ID

empid_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Enter Employee ID",
    width=280,
    height=50,
    corner_radius=12,
    font=("Arial", 15)
)

empid_entry.grid(row=0, column=0, padx=15, pady=15)

# NAME

name_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Enter Full Name",
    width=280,
    height=50,
    corner_radius=12,
    font=("Arial", 15)
)

name_entry.grid(row=0, column=1, padx=15, pady=15)

# SALARY

salary_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Enter Salary",
    width=280,
    height=50,
    corner_radius=12,
    font=("Arial", 15)
)

salary_entry.grid(row=0, column=2, padx=15, pady=15)

# PLACE

place_entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Enter Place",
    width=280,
    height=50,
    corner_radius=12,
    font=("Arial", 15)
)

place_entry.grid(row=1, column=0, padx=15, pady=15)

# DEPARTMENT

dept_entry = ctk.CTkComboBox(
    input_frame,
    values=["HR", "IT", "Finance", "Marketing"],
    width=280,
    height=50,
    corner_radius=12,
    font=("Arial", 15)
)

dept_entry.set("Select Department")

dept_entry.grid(row=1, column=1, padx=15, pady=15)

# ---------------- SYSTEM STATUS CARD ---------------- #

status_frame = ctk.CTkFrame(
    input_frame,
    width=280,
    height=120,
    corner_radius=18,
    fg_color="#111827",
    border_width=1,
    border_color="#00BFFF"
)

status_frame.grid(row=1, column=2, padx=15, pady=15)

status_title = ctk.CTkLabel(
    status_frame,
    text="System Status",
    font=("Poppins", 18, "bold"),
    text_color="#00BFFF"
)

status_title.pack(pady=(18, 5))

status_text = ctk.CTkLabel(
    status_frame,
    text="Employee Database\nConnected Successfully",
    font=("Arial", 14),
    justify="center",
    text_color="#D1D5DB"
)

status_text.pack(pady=5)

status_icon = ctk.CTkLabel(
    status_frame,
    text="● ONLINE",
    font=("Poppins", 16, "bold"),
    text_color="#22C55E"
)

status_icon.pack(pady=(5, 10))

# ---------------- ACTION FRAME ---------------- #

action_frame = ctk.CTkFrame(
    content_frame,
    width=280,
    height=330,
    fg_color="#02152B",
    border_width=1,
    border_color="#00BFFF",
    corner_radius=20
)

action_frame.pack(side="right", fill="y")

action_title = ctk.CTkLabel(
    action_frame,
    text="Actions",
    font=("Poppins", 28, "bold"),
    text_color="#00BFFF"
)

action_title.pack(anchor="w", padx=20, pady=20)

# SAVE BUTTON

save_btn = ctk.CTkButton(
    action_frame,
    text="Save Employee",
    width=220,
    height=50,
    corner_radius=12,
    fg_color="#16A34A",
    hover_color="#15803D",
    font=("Poppins", 16, "bold"),
    command=save_employee
)

save_btn.pack(pady=10)

# UPDATE BUTTON

update_btn = ctk.CTkButton(
    action_frame,
    text="Update Employee",
    width=220,
    height=50,
    corner_radius=12,
    fg_color="#F59E0B",
    hover_color="#D97706",
    font=("Poppins", 16, "bold"),
    command=update_employee
)

update_btn.pack(pady=10)

# DELETE BUTTON

delete_btn = ctk.CTkButton(
    action_frame,
    text="Delete Employee",
    width=220,
    height=50,
    corner_radius=12,
    fg_color="#EF4444",
    hover_color="#DC2626",
    font=("Poppins", 16, "bold"),
    command=delete_employee
)

delete_btn.pack(pady=10)

# VIEW BUTTON

view_btn = ctk.CTkButton(
    action_frame,
    text="View Employees",
    width=220,
    height=50,
    corner_radius=12,
    fg_color="#16A34A",
    hover_color="#15803D",
    font=("Poppins", 16, "bold"),
    command=view_employees
)

view_btn.pack(pady=10)

# CLEAR BUTTON

clear_btn = ctk.CTkButton(
    action_frame,
    text="Clear Fields",
    width=220,
    height=50,
    corner_radius=12,
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    font=("Poppins", 16, "bold"),
    command=clear_fields
)

clear_btn.pack(pady=10)

# ---------------- TABLE SECTION ---------------- #

records_frame = ctk.CTkFrame(
    main_area,
    fg_color="#02152B",
    border_width=1,
    border_color="#00BFFF",
    corner_radius=20
)

records_frame.pack(fill="both", expand=True, padx=20, pady=20)

records_title = ctk.CTkLabel(
    records_frame,
    text="Employee Records",
    font=("Poppins", 28, "bold"),
    text_color="#00BFFF"
)

records_title.pack(anchor="w", padx=20, pady=15)

# ---------------- TREEVIEW STYLE ---------------- #

style = ttk.Style()

style.theme_use("default")

style.configure(
    "Treeview",
    background="#02152B",
    foreground="white",
    rowheight=40,
    fieldbackground="#02152B",
    bordercolor="#00BFFF",
    font=("Arial", 13)
)

style.configure(
    "Treeview.Heading",
    background="#312E81",
    foreground="white",
    font=("Poppins", 14, "bold")
)

# ---------------- EMPLOYEE TABLE ---------------- #

employee_table = ttk.Treeview(
    records_frame,
    columns=("ID", "Name", "Salary", "Place", "Department"),
    show="headings",
    height=10
)

employee_table.heading("ID", text="Employee ID")
employee_table.heading("Name", text="Full Name")
employee_table.heading("Salary", text="Salary")
employee_table.heading("Place", text="Place")
employee_table.heading("Department", text="Department")

employee_table.column("ID", width=150)
employee_table.column("Name", width=300)
employee_table.column("Salary", width=180)
employee_table.column("Place", width=220)
employee_table.column("Department", width=220)

employee_table.pack(fill="both", expand=True, padx=20, pady=20)

employee_table.bind(
    "<ButtonRelease-1>",
    select_record
)

# ---------------- LOAD DATA ---------------- #

view_employees()

# ---------------- RUN APP ---------------- #

root.mainloop()

# ---------------- CLOSE MYSQL ---------------- #

cursor.close()
conn.close()