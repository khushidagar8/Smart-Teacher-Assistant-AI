
import tkinter as tk
from tkinter import ttk, messagebox

# Main Window
root = tk.Tk()
root.title("Smart Teacher Assistant Pro")
root.geometry("1150x750")
root.configure(bg="#071426")

students = []
attendance = []

# Header
header = tk.Frame(root, bg="#102A43", height=85)
header.pack(fill="x")

tk.Label(
    header,
    text="SMART TEACHER ASSISTANT PRO",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#102A43"
).pack(pady=23)

# Dashboard Heading
tk.Label(
    root,
    text="Teacher Dashboard",
    font=("Arial", 25, "bold"),
    fg="#38BDF8",
    bg="#071426"
).pack(pady=20)

# Statistics
stats = tk.Frame(root, bg="#071426")
stats.pack(pady=10)

def create_card(title, value, column):
    card = tk.Frame(
        stats, bg="#16324F",
        width=245, height=120
    )
    card.grid(row=0, column=column, padx=10)
    card.pack_propagate(False)

    tk.Label(
        card, text=title,
        font=("Arial", 14, "bold"),
        fg="white", bg="#16324F"
    ).pack(pady=15)

    label = tk.Label(
        card, text=value,
        font=("Arial", 23, "bold"),
        fg="#38BDF8", bg="#16324F"
    )
    label.pack()

    return label

student_count = create_card("Total Students", "0", 0)
present_count = create_card("Present Today", "0", 1)
subject_count = create_card("Subjects", "06", 2)
homework_count = create_card("Assignments", "00", 3)

# Student Management
def student_management():
    win = tk.Toplevel(root)
    win.title("Student Management")
    win.geometry("750x600")
    win.configure(bg="#071426")

    tk.Label(
        win, text="STUDENT MANAGEMENT",
        font=("Arial", 21, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    form = tk.Frame(win, bg="#071426")
    form.pack(pady=10)

    entries = []

    for label in ["Student Name", "Roll Number", "Class"]:
        tk.Label(
            form, text=label,
            fg="white", bg="#071426",
            font=("Arial", 12)
        ).pack()

        entry = tk.Entry(form, font=("Arial", 13))
        entry.pack(pady=5)
        entries.append(entry)

    table = ttk.Treeview(
        win,
        columns=("Name", "Roll", "Class"),
        show="headings"
    )

    for col in ("Name", "Roll", "Class"):
        table.heading(col, text=col)
        table.column(col, width=180)

    table.pack(pady=15, fill="x", padx=20)

    def add_student():
        name, roll, cls = [
            e.get().strip() for e in entries
        ]

        if not name or not roll or not cls:
            messagebox.showwarning(
                "Warning", "Fill all details!"
            )
            return

        if any(s[1] == roll for s in students):
            messagebox.showwarning(
                "Warning", "Roll number already exists!"
            )
            return

        students.append((name, roll, cls))
        table.insert("", "end", values=(name, roll, cls))

        student_count.config(text=str(len(students)))

        for e in entries:
            e.delete(0, tk.END)

        messagebox.showinfo(
            "Success", "Student Added Successfully!"
        )

    tk.Button(
        win, text="ADD STUDENT",
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=add_student
    ).pack(pady=12)

# Attendance Management
def attendance_management():
    win = tk.Toplevel(root)
    win.title("Attendance Management")
    win.geometry("650x550")
    win.configure(bg="#071426")

    tk.Label(
        win, text="ATTENDANCE MANAGEMENT",
        font=("Arial", 20, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    table = ttk.Treeview(
        win, columns=("Name", "Roll", "Status"),
        show="headings"
    )

    for col in ("Name", "Roll", "Status"):
        table.heading(col, text=col)
        table.column(col, width=150)

    table.pack(pady=20, fill="x", padx=20)

    status = tk.StringVar(value="Present")

    for s in students:
        table.insert(
            "", "end",
            values=(s[0], s[1], "Not Marked")
        )

    def mark_attendance():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning", "Select a student first!"
            )
            return

        item = selected[0]
        values = list(table.item(item, "values"))
        values[2] = status.get()
        table.item(item, values=values)

        attendance[:] = [
            a for a in attendance if a[0] != values[1]
        ]
        attendance.append((values[1], status.get()))

        present_count.config(
            text=str(sum(1 for a in attendance
                         if a[1] == "Present"))
        )

        messagebox.showinfo(
            "Success", "Attendance Updated!"
        )

    tk.Radiobutton(
        win, text="Present",
        variable=status, value="Present",
        fg="white", bg="#071426",
        selectcolor="#16324F"
    ).pack()

    tk.Radiobutton(
        win, text="Absent",
        variable=status, value="Absent",
        fg="white", bg="#071426",
        selectcolor="#16324F"
    ).pack()

    tk.Button(
        win, text="MARK ATTENDANCE",
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=mark_attendance
    ).pack(pady=15)

# Marks Management
def marks_management():
    win = tk.Toplevel(root)
    win.title("Marks Management")
    win.geometry("550x450")
    win.configure(bg="#071426")

    tk.Label(
        win, text="MARKS & RESULTS",
        font=("Arial", 21, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=25)

    name = tk.Entry(win, font=("Arial", 13))
    name.pack(pady=10)
    name.insert(0, "Student Name")

    marks = tk.Entry(win, font=("Arial", 13))
    marks.pack(pady=10)
    marks.insert(0, "Enter Marks (0-100)")

    result = tk.Label(
        win, text="Result will appear here",
        font=("Arial", 15, "bold"),
        fg="white", bg="#071426"
    )
    result.pack(pady=25)

    def calculate():
        try:
            score = float(marks.get())

            if not 0 <= score <= 100:
                raise ValueError

            grade = (
                "A+" if score >= 90 else
                "A" if score >= 80 else
                "B" if score >= 70 else
                "C" if score >= 60 else
                "D" if score >= 40 else
                "Needs Improvement"
            )

            result.config(
                text=f"{name.get()}: {score}% | {grade}"
            )

        except ValueError:
            messagebox.showerror(
                "Error", "Enter valid marks between 0 and 100!"
            )

    tk.Button(
        win, text="GENERATE RESULT",
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=calculate
    ).pack(pady=10)

# Homework Management
def homework_management():
    win = tk.Toplevel(root)
    win.title("Homework Management")
    win.geometry("600x500")
    win.configure(bg="#071426")

    tk.Label(
        win, text="HOMEWORK MANAGER",
        font=("Arial", 21, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    subject = tk.Entry(win, font=("Arial", 13))
    subject.pack(pady=10)
    subject.insert(0, "Subject")

    task = tk.Entry(win, font=("Arial", 13), width=40)
    task.pack(pady=10)
    task.insert(0, "Homework Details")

    task_list = tk.Listbox(win, width=65, height=12)
    task_list.pack(pady=15)

    def add_task():
        sub = subject.get().strip()
        work = task.get().strip()

        if not sub or not work:
            messagebox.showwarning(
                "Warning", "Enter subject and homework!"
            )
            return

        task_list.insert(tk.END, sub + " - " + work)
        homework_count.config(
            text=str(task_list.size())
        )
        subject.delete(0, tk.END)
        task.delete(0, tk.END)

    tk.Button(
        win, text="ADD HOMEWORK",
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=add_task
    ).pack(pady=10)

# About
def about_project():
    messagebox.showinfo(
        "About Project",
        "Smart Teacher Assistant Pro\n"
        "Developed using Python and Tkinter\n"
        "A Classroom Management Application"
    )

# Dashboard Buttons
tk.Label(
    root, text="CLASSROOM MANAGEMENT",
    font=("Arial", 17, "bold"),
    fg="white", bg="#071426"
).pack(pady=20)

modules = [
    ("Student Management", student_management),
    ("Attendance Management", attendance_management),
    ("Marks & Results", marks_management),
    ("Homework Management", homework_management),
    ("About Project", about_project)
]

button_frame = tk.Frame(root, bg="#071426")
button_frame.pack()

for i, (name, function) in enumerate(modules):
    tk.Button(
        button_frame,
        text=name,
        width=25,
        height=2,
        font=("Arial", 12, "bold"),
        bg="#1677B8",
        fg="white",
        activebackground="#38BDF8",
        command=function
    ).grid(row=i // 2, column=i % 2, padx=15, pady=10)

tk.Label(
    root,
    text="Smart Education | Smart Management | Better Learning",
    font=("Arial", 11),
    fg="#94A3B8",
    bg="#071426"
).pack(side="bottom", pady=15)

root.mainloop()
