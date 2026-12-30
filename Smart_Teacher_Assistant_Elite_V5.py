
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import html
import webbrowser
from datetime import date

DATA_FILE = "teacher_elite_v5.json"
students = []
attendance = {}

BG = "#071426"
CARD = "#16324F"
BLUE = "#1677B8"
CYAN = "#38BDF8"

SUBJECTS = ["Python", "Mathematics", "English",
            "Chemistry", "Electronics"]

# DATABASE
def load_data():
    global students, attendance
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
            students = data.get("students", [])
            attendance = data.get("attendance", {})
        except (OSError, json.JSONDecodeError):
            students = []
            attendance = {}

    for student in students:
        student.setdefault("marks", {})

def save_data():
    try:
        with open(DATA_FILE, "w") as f:
            json.dump({
                "students": students,
                "attendance": attendance
            }, f, indent=4)
    except OSError:
        messagebox.showerror("Error", "Database could not be saved!")

load_data()

def grade(percent):
    if percent >= 90:
        return "A+"
    if percent >= 80:
        return "A"
    if percent >= 70:
        return "B"
    if percent >= 60:
        return "C"
    if percent >= 40:
        return "D"
    return "Needs Improvement"

def get_average(student):
    marks = student["marks"]
    if not marks:
        return None
    return sum(marks.values()) / len(marks)

def get_student(roll):
    return next(
        (s for s in students if s["roll"] == roll),
        None
    )

# MAIN WINDOW
root = tk.Tk()
root.title("Smart Teacher Assistant Elite V5")
root.geometry("1150x750")
root.configure(bg=BG)

# LOGIN SCREEN
def login_screen():
    for widget in root.winfo_children():
        widget.destroy()

    frame = tk.Frame(root, bg=CARD, padx=50, pady=40)
    frame.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        frame, text="SMART TEACHER ASSISTANT",
        font=("Arial", 22, "bold"),
        fg=CYAN, bg=CARD
    ).pack(pady=15)

    tk.Label(
        frame, text="TEACHER LOGIN",
        font=("Arial", 16, "bold"),
        fg="white", bg=CARD
    ).pack(pady=10)

    tk.Label(frame, text="Username",
             fg="white", bg=CARD).pack()

    username = tk.Entry(frame, font=("Arial", 13))
    username.pack(pady=8)

    tk.Label(frame, text="Password",
             fg="white", bg=CARD).pack()

    password = tk.Entry(frame, show="*",
                        font=("Arial", 13))
    password.pack(pady=8)

    def check_login():
        if username.get() == "teacher" and password.get() == "1234":
            dashboard()
        else:
            messagebox.showerror(
                "Login Failed", "Incorrect username or password!"
            )

    tk.Button(
        frame, text="LOGIN",
        font=("Arial", 13, "bold"),
        bg=BLUE, fg="white",
        width=20, command=check_login
    ).pack(pady=20)

    tk.Label(
        frame, text="Demo Login: teacher / 1234",
        fg="#CBD5E1", bg=CARD
    ).pack()

# DASHBOARD
def dashboard():
    for widget in root.winfo_children():
        widget.destroy()

    header = tk.Frame(root, bg="#102A43", height=85)
    header.pack(fill="x")

    tk.Label(
        header, text="SMART TEACHER ASSISTANT ELITE",
        font=("Arial", 23, "bold"),
        fg="white", bg="#102A43"
    ).pack(pady=22)

    tk.Label(
        root, text="TEACHER DASHBOARD",
        font=("Arial", 24, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    stats = tk.Frame(root, bg=BG)
    stats.pack(pady=10)

    scored = [
        get_average(s) for s in students
        if get_average(s) is not None
    ]

    present = sum(
        1 for v in attendance.values()
        if v == "Present"
    )

    values = [
        ("TOTAL STUDENTS", len(students)),
        ("AVERAGE MARKS",
         f"{sum(scored)/len(scored):.1f}%" if scored else "0%"),
        ("PRESENT TODAY", present),
        ("SUBJECTS", len(SUBJECTS))
    ]

    for i, (title, value) in enumerate(values):
        card = tk.Frame(
            stats, bg=CARD,
            width=245, height=110
        )
        card.grid(row=0, column=i, padx=8)
        card.pack_propagate(False)

        tk.Label(
            card, text=title,
            fg="white", bg=CARD,
            font=("Arial", 12, "bold")
        ).pack(pady=12)

        tk.Label(
            card, text=str(value),
            fg=CYAN, bg=CARD,
            font=("Arial", 22, "bold")
        ).pack()

    tk.Label(
        root, text="MANAGEMENT MODULES",
        font=("Arial", 17, "bold"),
        fg="white", bg=BG
    ).pack(pady=20)

    modules = [
        ("Student Management", student_management),
        ("Subject-wise Marks", marks_management),
        ("Attendance System", attendance_management),
        ("Student Report Card", report_card),
        ("Performance Analytics", analytics),
        ("Logout", login_screen)
    ]

    panel = tk.Frame(root, bg=BG)
    panel.pack()

    for i, (name, action) in enumerate(modules):
        tk.Button(
            panel, text=name,
            width=27, height=2,
            font=("Arial", 12, "bold"),
            bg=BLUE, fg="white",
            activebackground=CYAN,
            command=action
        ).grid(row=i//2, column=i%2, padx=15, pady=10)

    tk.Label(
        root,
        text="Smart Education | Better Management | Student Success",
        fg="#94A3B8", bg=BG,
        font=("Arial", 11)
    ).pack(side="bottom", pady=15)

# STUDENT MANAGEMENT
def student_management():
    win = tk.Toplevel(root)
    win.title("Student Management")
    win.geometry("800x620")
    win.configure(bg=BG)

    tk.Label(
        win, text="STUDENT DATABASE",
        font=("Arial", 21, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=15)

    entries = []

    for label in ["Student Name", "Roll Number", "Class"]:
        tk.Label(
            win, text=label,
            fg="white", bg=BG
        ).pack()

        e = tk.Entry(win, font=("Arial", 12))
        e.pack(pady=5)
        entries.append(e)

    table = ttk.Treeview(
        win,
        columns=("Name", "Roll", "Class"),
        show="headings"
    )

    for col in ("Name", "Roll", "Class"):
        table.heading(col, text=col)
        table.column(col, width=180)

    table.pack(fill="both", expand=True, padx=20, pady=15)

    def refresh():
        table.delete(*table.get_children())
        for s in students:
            table.insert(
                "", "end",
                values=(s["name"], s["roll"], s["class"])
            )

    def add():
        name, roll, cls = [e.get().strip() for e in entries]

        if not all([name, roll, cls]):
            messagebox.showwarning("Warning", "Fill all details!")
            return

        if get_student(roll):
            messagebox.showwarning("Warning", "Roll already exists!")
            return

        students.append({
            "name": name,
            "roll": roll,
            "class": cls,
            "marks": {}
        })

        save_data()
        refresh()

        for e in entries:
            e.delete(0, tk.END)

        messagebox.showinfo("Success", "Student added!")

    def delete():
        selected = table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a student!")
            return

        values = table.item(selected[0], "values")
        roll = values[1]

        if messagebox.askyesno("Confirm", "Delete student?"):
            students[:] = [
                s for s in students if s["roll"] != roll
            ]
            attendance.pop(roll, None)
            save_data()
            refresh()

    controls = tk.Frame(win, bg=BG)
    controls.pack(pady=10)

    tk.Button(
        controls, text="ADD STUDENT",
        bg=BLUE, fg="white", command=add
    ).grid(row=0, column=0, padx=10)

    tk.Button(
        controls, text="DELETE STUDENT",
        bg="#B83232", fg="white", command=delete
    ).grid(row=0, column=1, padx=10)

    refresh()

# SUBJECT-WISE MARKS
def marks_management():
    win = tk.Toplevel(root)
    win.title("Subject-wise Marks")
    win.geometry("650x550")
    win.configure(bg=BG)

    tk.Label(
        win, text="SUBJECT-WISE MARKS",
        font=("Arial", 21, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    combo = ttk.Combobox(
        win, state="readonly", width=35,
        values=[
            s["roll"] + " - " + s["name"]
            for s in students
        ]
    )
    combo.pack(pady=15)

    subject = ttk.Combobox(
        win, state="readonly",
        values=SUBJECTS, width=32
    )
    subject.pack(pady=15)

    marks = tk.Entry(win, font=("Arial", 13))
    marks.pack(pady=15)
    marks.insert(0, "Enter marks out of 100")

    def save_marks():
        if not combo.get() or not subject.get():
            messagebox.showwarning(
                "Warning", "Select student and subject!"
            )
            return

        try:
            score = float(marks.get())
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error", "Enter valid marks from 0 to 100!"
            )
            return

        roll = combo.get().split(" - ")[0]
        student = get_student(roll)

        student["marks"][subject.get()] = score
        save_data()

        average = get_average(student)

        messagebox.showinfo(
            "Saved",
            f"Marks saved successfully!\n"
            f"Student Average: {average:.1f}%"
        )

    tk.Button(
        win, text="SAVE SUBJECT MARKS",
        bg=BLUE, fg="white",
        font=("Arial", 12, "bold"),
        command=save_marks
    ).pack(pady=20)

# ATTENDANCE
def attendance_management():
    win = tk.Toplevel(root)
    win.title("Attendance Management")
    win.geometry("650x500")
    win.configure(bg=BG)

    tk.Label(
        win, text="DAILY ATTENDANCE",
        font=("Arial", 21, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    combo = ttk.Combobox(
        win, state="readonly", width=35,
        values=[
            s["roll"] + " - " + s["name"]
            for s in students
        ]
    )
    combo.pack(pady=20)

    status = tk.StringVar(value="Present")

    for value in ["Present", "Absent"]:
        tk.Radiobutton(
            win, text=value,
            variable=status, value=value,
            fg="white", bg=BG,
            selectcolor=CARD
        ).pack()

    def save_attendance():
        if not combo.get():
            messagebox.showwarning(
                "Warning", "Select a student!"
            )
            return

        roll = combo.get().split(" - ")[0]
        attendance[roll] = status.get()

        save_data()

        messagebox.showinfo(
            "Success", "Attendance saved!"
        )

    tk.Button(
        win, text="SAVE ATTENDANCE",
        bg=BLUE, fg="white",
        command=save_attendance
    ).pack(pady=20)

# REPORT CARD
def report_card():
    win = tk.Toplevel(root)
    win.title("Student Report Card")
    win.geometry("700x600")
    win.configure(bg=BG)

    tk.Label(
        win, text="STUDENT REPORT CARD",
        font=("Arial", 22, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    combo = ttk.Combobox(
        win, state="readonly", width=40,
        values=[
            s["roll"] + " - " + s["name"]
            for s in students
        ]
    )
    combo.pack(pady=15)

    output = tk.Text(
        win, width=70, height=17,
        font=("Arial", 11)
    )
    output.pack(padx=15, pady=10)

    def generate():
        if not combo.get():
            messagebox.showwarning(
                "Warning", "Select a student!"
            )
            return

        roll = combo.get().split(" - ")[0]
        s = get_student(roll)

        output.delete("1.0", tk.END)

        output.insert(tk.END, "SMART TEACHER ASSISTANT\n")
        output.insert(tk.END, "STUDENT ACADEMIC REPORT\n")
        output.insert(tk.END, "=" * 45 + "\n")
        output.insert(tk.END, f"Name: {s['name']}\n")
        output.insert(tk.END, f"Roll Number: {s['roll']}\n")
        output.insert(tk.END, f"Class: {s['class']}\n")
        output.insert(tk.END, f"Date: {date.today()}\n")
        output.insert(tk.END, "-" * 45 + "\n")

        for sub, marks in s["marks"].items():
            output.insert(
                tk.END,
                f"{sub}: {marks}/100 | Grade: {grade(marks)}\n"
            )

        average = get_average(s)

        if average is not None:
            output.insert(tk.END, "-" * 45 + "\n")
            output.insert(
                tk.END,
                f"Average: {average:.2f}%\n"
            )
            output.insert(
                tk.END,
                f"Overall Grade: {grade(average)}\n"
            )
        else:
            output.insert(
                tk.END, "\nNo subject marks available.\n"
            )

    def export_report():
        if not combo.get():
            messagebox.showwarning(
                "Warning", "Generate a report first!"
            )
            return

        roll = combo.get().split(" - ")[0]
        s = get_student(roll)

        average = get_average(s)
        rows = ""

        for sub, marks in s["marks"].items():
            rows += (
                "<tr><td>" + html.escape(sub) +
                "</td><td>" + str(marks) +
                "</td><td>" + grade(marks) +
                "</td></tr>"
            )

        avg_text = (
            f"{average:.2f}%" if average is not None
            else "Not Available"
        )

        page = f"""
        <html>
        <head>
        <title>Student Report Card</title>
        <style>
        body {{
            font-family: Arial;
            background: #edf4fa;
            padding: 35px;
        }}
        .report {{
            background: white;
            max-width: 750px;
            margin: auto;
            padding: 35px;
            border-radius: 12px;
            box-shadow: 0 4px 15px #bbb;
        }}
        h1 {{ color: #123456; text-align: center; }}
        h2 {{ color: #1677B8; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{
            border: 1px solid #bbb;
            padding: 12px;
            text-align: left;
        }}
        th {{ background: #1677B8; color: white; }}
        </style>
        </head>
        <body>
        <div class="report">
        <h1>SMART TEACHER ASSISTANT</h1>
        <h2>STUDENT REPORT CARD</h2>
        <p><b>Name:</b> {html.escape(s['name'])}</p>
        <p><b>Roll:</b> {html.escape(s['roll'])}</p>
        <p><b>Class:</b> {html.escape(s['class'])}</p>
        <p><b>Date:</b> {date.today()}</p>
        <table>
        <tr><th>Subject</th><th>Marks</th><th>Grade</th></tr>
        {rows}
        </table>
        <h2>Overall Average: {avg_text}</h2>
        <p>Generated by Smart Teacher Assistant.</p>
        </div>
        </body>
        </html>
        """

        filename = "Report_" + roll + ".html"

        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(page)

            webbrowser.open(os.path.abspath(filename))

            messagebox.showinfo(
                "Success", "Report card exported successfully!"
            )
        except OSError:
            messagebox.showerror(
                "Error", "Report could not be exported!"
            )

    tk.Button(
        win, text="GENERATE REPORT",
        bg=BLUE, fg="white",
        command=generate
    ).pack(pady=5)

    tk.Button(
        win, text="EXPORT REPORT CARD",
        bg="#16865C", fg="white",
        command=export_report
    ).pack(pady=5)

# PERFORMANCE ANALYTICS
def analytics():
    win = tk.Toplevel(root)
    win.title("Performance Analytics")
    win.geometry("850x550")
    win.configure(bg=BG)

    tk.Label(
        win, text="STUDENT PERFORMANCE ANALYTICS",
        font=("Arial", 20, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    table = ttk.Treeview(
        win,
        columns=("Rank", "Name", "Average", "Grade", "Remarks"),
        show="headings"
    )

    for col in ("Rank", "Name", "Average", "Grade", "Remarks"):
        table.heading(col, text=col)
        table.column(col, width=140)

    table.pack(fill="both", expand=True, padx=20, pady=20)

    ranked = sorted(
        [s for s in students if get_average(s) is not None],
        key=lambda s: get_average(s),
        reverse=True
    )

    for rank, s in enumerate(ranked, 1):
        avg = get_average(s)

        remark = (
            "Excellent" if avg >= 80 else
            "Good Progress" if avg >= 60 else
            "Needs Practice" if avg >= 40 else
            "Extra Support"
        )

        table.insert(
            "", "end",
            values=(
                rank, s["name"],
                f"{avg:.1f}%",
                grade(avg), remark
            )
        )

    if not ranked:
        messagebox.showinfo(
            "Information", "No marks available for analysis."
        )

# START
login_screen()
root.mainloop()
