
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

DATA_FILE = "teacher_data_v4.json"

students = []
attendance = {}

# Load saved data
def load_data():
    global students, attendance
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                students = data.get("students", [])
                attendance = data.get("attendance", {})
        except (json.JSONDecodeError, OSError):
            students = []
            attendance = {}

def save_data():
    data = {
        "students": students,
        "attendance": attendance
    }
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
    except OSError:
        messagebox.showerror("Error", "Unable to save data!")

load_data()

# Main Window
root = tk.Tk()
root.title("Smart Teacher Assistant Ultimate V4")
root.geometry("1200x760")
root.configure(bg="#071426")

# Theme
BG = "#071426"
CARD = "#16324F"
BLUE = "#1677B8"
CYAN = "#38BDF8"

# Header
header = tk.Frame(root, bg="#102A43", height=85)
header.pack(fill="x")

tk.Label(
    header,
    text="SMART TEACHER ASSISTANT ULTIMATE",
    font=("Arial", 23, "bold"),
    fg="white", bg="#102A43"
).pack(pady=23)

tk.Label(
    root, text="TEACHER CONTROL CENTER",
    font=("Arial", 23, "bold"),
    fg=CYAN, bg=BG
).pack(pady=20)

# Dashboard Cards
stats = tk.Frame(root, bg=BG)
stats.pack(pady=10)

def make_card(title, col):
    frame = tk.Frame(
        stats, bg=CARD, width=260, height=115
    )
    frame.grid(row=0, column=col, padx=9)
    frame.pack_propagate(False)

    tk.Label(
        frame, text=title,
        font=("Arial", 13, "bold"),
        fg="white", bg=CARD
    ).pack(pady=12)

    value = tk.Label(
        frame, text="0",
        font=("Arial", 23, "bold"),
        fg=CYAN, bg=CARD
    )
    value.pack()
    return value

total_card = make_card("TOTAL STUDENTS", 0)
avg_card = make_card("AVERAGE MARKS", 1)
present_card = make_card("PRESENT TODAY", 2)
top_card = make_card("TOP SCORE", 3)

def grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    return "Needs Improvement"

def update_dashboard():
    total_card.config(text=str(len(students)))

    scores = [
        s["marks"] for s in students
        if s.get("marks") is not None
    ]

    if scores:
        avg_card.config(
            text=f"{sum(scores)/len(scores):.1f}%"
        )
        top_card.config(text=str(max(scores)))
    else:
        avg_card.config(text="0%")
        top_card.config(text="0")

    present_card.config(
        text=str(sum(
            1 for status in attendance.values()
            if status == "Present"
        ))
    )

# Student Management
def student_management():
    win = tk.Toplevel(root)
    win.title("Student Management")
    win.geometry("850x650")
    win.configure(bg=BG)

    tk.Label(
        win, text="STUDENT DATABASE",
        font=("Arial", 21, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=15)

    form = tk.Frame(win, bg=BG)
    form.pack(pady=10)

    entries = []

    for label in ["Student Name", "Roll Number", "Class"]:
        tk.Label(
            form, text=label,
            fg="white", bg=BG
        ).pack()

        entry = tk.Entry(form, font=("Arial", 12))
        entry.pack(pady=4)
        entries.append(entry)

    search = tk.Entry(win, font=("Arial", 12), width=35)
    search.pack(pady=8)
    search.insert(0, "Search by name or roll number")

    table = ttk.Treeview(
        win,
        columns=("Name", "Roll", "Class", "Marks"),
        show="headings"
    )

    for col in ("Name", "Roll", "Class", "Marks"):
        table.heading(col, text=col)
        table.column(col, width=150)

    table.pack(fill="both", expand=True, padx=15, pady=10)

    def refresh(query=""):
        table.delete(*table.get_children())

        for s in students:
            text = (s["name"] + " " + s["roll"]).lower()

            if query.lower() in text:
                marks = s.get("marks")
                table.insert(
                    "", "end",
                    values=(
                        s["name"], s["roll"],
                        s["class"],
                        marks if marks is not None else "Not Added"
                    )
                )

    def add_student():
        name, roll, cls = [
            e.get().strip() for e in entries
        ]

        if not all([name, roll, cls]):
            messagebox.showwarning(
                "Warning", "Fill all details!"
            )
            return

        if any(s["roll"] == roll for s in students):
            messagebox.showwarning(
                "Warning", "Roll number already exists!"
            )
            return

        students.append({
            "name": name,
            "roll": roll,
            "class": cls,
            "marks": None
        })

        save_data()
        refresh()
        update_dashboard()

        for e in entries:
            e.delete(0, tk.END)

        messagebox.showinfo(
            "Success", "Student saved permanently!"
        )

    def search_student():
        query = search.get().strip()
        if query == "Search by name or roll number":
            query = ""
        refresh(query)

    def update_student():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning", "Select a student first!"
            )
            return

        values = table.item(selected[0], "values")
        student = next(
            (s for s in students if s["roll"] == values[1]),
            None
        )

        if student:
            for entry, key in zip(
                entries, ["name", "roll", "class"]
            ):
                entry.delete(0, tk.END)
                entry.insert(0, student[key])

            def confirm_update():
                name, roll, cls = [
                    e.get().strip() for e in entries
                ]

                if not all([name, roll, cls]):
                    messagebox.showwarning(
                        "Warning", "Fill all details!"
                    )
                    return

                if any(
                    s["roll"] == roll and s is not student
                    for s in students
                ):
                    messagebox.showwarning(
                        "Warning", "Roll number already exists!"
                    )
                    return

                old_roll = student["roll"]
                student.update({
                    "name": name,
                    "roll": roll,
                    "class": cls
                })

                if old_roll != roll and old_roll in attendance:
                    attendance[roll] = attendance.pop(old_roll)

                save_data()
                refresh()
                update_dashboard()
                messagebox.showinfo(
                    "Success", "Student updated!"
                )

                update_btn.config(
                    text="UPDATE STUDENT",
                    command=update_student
                )

            update_btn.config(
                text="CONFIRM UPDATE",
                command=confirm_update
            )

    def delete_student():
        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning", "Select a student first!"
            )
            return

        values = table.item(selected[0], "values")
        roll = values[1]

        if messagebox.askyesno(
            "Confirm", "Delete this student?"
        ):
            students[:] = [
                s for s in students if s["roll"] != roll
            ]
            attendance.pop(roll, None)

            save_data()
            refresh()
            update_dashboard()

            for e in entries:
                e.delete(0, tk.END)

    controls = tk.Frame(win, bg=BG)
    controls.pack(pady=12)

    tk.Button(
        controls, text="ADD STUDENT",
        bg=BLUE, fg="white",
        command=add_student, width=17
    ).grid(row=0, column=0, padx=5)

    tk.Button(
        controls, text="SEARCH",
        bg=BLUE, fg="white",
        command=search_student, width=14
    ).grid(row=0, column=1, padx=5)

    update_btn = tk.Button(
        controls, text="UPDATE STUDENT",
        bg=BLUE, fg="white",
        command=update_student, width=17
    )
    update_btn.grid(row=0, column=2, padx=5)

    tk.Button(
        controls, text="DELETE",
        bg="#B83232", fg="white",
        command=delete_student, width=12
    ).grid(row=0, column=3, padx=5)

    refresh()

# Marks Management
def marks_management():
    win = tk.Toplevel(root)
    win.title("Marks Management")
    win.geometry("550x450")
    win.configure(bg=BG)

    tk.Label(
        win, text="MARKS MANAGEMENT",
        font=("Arial", 20, "bold"),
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

    entry = tk.Entry(win, font=("Arial", 13))
    entry.pack(pady=15)
    entry.insert(0, "Enter Marks (0-100)")

    def save_marks():
        if not combo.get():
            messagebox.showwarning(
                "Warning", "Select a student!"
            )
            return

        try:
            score = float(entry.get())
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Error", "Enter valid marks!"
            )
            return

        roll = combo.get().split(" - ")[0]
        student = next(
            s for s in students if s["roll"] == roll
        )
        student["marks"] = score

        save_data()
        update_dashboard()

        messagebox.showinfo(
            "Success",
            f"Marks saved! Grade: {grade(score)}"
        )

    tk.Button(
        win, text="SAVE MARKS",
        bg=BLUE, fg="white",
        command=save_marks
    ).pack(pady=15)

# Attendance Management
def attendance_management():
    win = tk.Toplevel(root)
    win.title("Attendance Management")
    win.geometry("600x500")
    win.configure(bg=BG)

    tk.Label(
        win, text="ATTENDANCE SYSTEM",
        font=("Arial", 20, "bold"),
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

    status = tk.StringVar(value="Present")

    for value in ["Present", "Absent"]:
        tk.Radiobutton(
            win, text=value,
            variable=status, value=value,
            fg="white", bg=BG,
            selectcolor=CARD
        ).pack()

    def mark():
        if not combo.get():
            messagebox.showwarning(
                "Warning", "Select student!"
            )
            return

        roll = combo.get().split(" - ")[0]
        attendance[roll] = status.get()

        save_data()
        update_dashboard()

        messagebox.showinfo(
            "Success", "Attendance saved!"
        )

    tk.Button(
        win, text="SAVE ATTENDANCE",
        bg=BLUE, fg="white",
        command=mark
    ).pack(pady=15)

# AI Analysis
def ai_analysis():
    win = tk.Toplevel(root)
    win.title("AI Performance Analysis")
    win.geometry("800x550")
    win.configure(bg=BG)

    tk.Label(
        win, text="STUDENT PERFORMANCE ANALYTICS",
        font=("Arial", 19, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    table = ttk.Treeview(
        win,
        columns=("Name", "Roll", "Marks", "Grade", "Remarks"),
        show="headings"
    )

    for col in ("Name", "Roll", "Marks", "Grade", "Remarks"):
        table.heading(col, text=col)
        table.column(col, width=140)

    table.pack(fill="both", expand=True, padx=15, pady=15)

    ranked = sorted(
        [s for s in students if s.get("marks") is not None],
        key=lambda s: s["marks"],
        reverse=True
    )

    for s in ranked:
        score = s["marks"]

        remark = (
            "Excellent" if score >= 80 else
            "Good Progress" if score >= 60 else
            "Needs Practice" if score >= 40 else
            "Extra Support"
        )

        table.insert(
            "", "end",
            values=(
                s["name"], s["roll"],
                score, grade(score), remark
            )
        )

    if not ranked:
        messagebox.showinfo(
            "Information", "Add student marks first."
        )

# Student Ranking
def student_ranking():
    win = tk.Toplevel(root)
    win.title("Student Ranking")
    win.geometry("600x500")
    win.configure(bg=BG)

    tk.Label(
        win, text="TOP STUDENT RANKING",
        font=("Arial", 21, "bold"),
        fg=CYAN, bg=BG
    ).pack(pady=20)

    ranked = sorted(
        [s for s in students if s.get("marks") is not None],
        key=lambda s: s["marks"],
        reverse=True
    )

    for rank, s in enumerate(ranked, 1):
        tk.Label(
            win,
            text=f"#{rank}  {s['name']}  -  {s['marks']}%",
            font=("Arial", 13, "bold"),
            fg="white", bg=CARD,
            width=40, pady=10
        ).pack(pady=5)

    if not ranked:
        tk.Label(
            win, text="No marks available.",
            fg="white", bg=BG
        ).pack()

# Main Dashboard Buttons
tk.Label(
    root, text="MANAGEMENT MODULES",
    font=("Arial", 17, "bold"),
    fg="white", bg=BG
).pack(pady=20)

modules = [
    ("Student Management", student_management),
    ("Attendance Management", attendance_management),
    ("Marks Management", marks_management),
    ("AI Performance Analysis", ai_analysis),
    ("Student Ranking", student_ranking)
]

panel = tk.Frame(root, bg=BG)
panel.pack()

for i, (title, action) in enumerate(modules):
    tk.Button(
        panel, text=title,
        width=27, height=2,
        font=("Arial", 12, "bold"),
        bg=BLUE, fg="white",
        activebackground=CYAN,
        command=action
    ).grid(row=i//2, column=i%2, padx=12, pady=10)

tk.Label(
    root,
    text="Permanent Database | Smart Education | Better Learning",
    font=("Arial", 11),
    fg="#94A3B8", bg=BG
).pack(side="bottom", pady=15)

update_dashboard()
root.mainloop()
