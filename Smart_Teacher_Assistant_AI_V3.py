
import tkinter as tk
from tkinter import ttk, messagebox

students = []
attendance = {}

root = tk.Tk()
root.title("Smart Teacher Assistant AI V3")
root.geometry("1150x750")
root.configure(bg="#071426")

# Header
header = tk.Frame(root, bg="#102A43", height=85)
header.pack(fill="x")

tk.Label(
    header, text="SMART TEACHER ASSISTANT AI",
    font=("Arial", 24, "bold"),
    fg="white", bg="#102A43"
).pack(pady=22)

tk.Label(
    root, text="ADVANCED TEACHER DASHBOARD",
    font=("Arial", 23, "bold"),
    fg="#38BDF8", bg="#071426"
).pack(pady=20)

# Statistics
stats = tk.Frame(root, bg="#071426")
stats.pack(pady=10)

def make_card(title, value, col):
    frame = tk.Frame(
        stats, bg="#16324F",
        width=250, height=110
    )
    frame.grid(row=0, column=col, padx=8)
    frame.pack_propagate(False)

    tk.Label(
        frame, text=title,
        font=("Arial", 13, "bold"),
        fg="white", bg="#16324F"
    ).pack(pady=12)

    label = tk.Label(
        frame, text=value,
        font=("Arial", 23, "bold"),
        fg="#38BDF8", bg="#16324F"
    )
    label.pack()
    return label

total_label = make_card("Total Students", "0", 0)
avg_label = make_card("Average Marks", "0%", 1)
top_label = make_card("Top Score", "0", 2)
attendance_label = make_card("Present Students", "0", 3)

# Student Management
def student_window():
    win = tk.Toplevel(root)
    win.title("Student Management")
    win.geometry("700x600")
    win.configure(bg="#071426")

    tk.Label(
        win, text="STUDENT MANAGEMENT",
        font=("Arial", 20, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    entries = []

    for title in ["Student Name", "Roll Number", "Class"]:
        tk.Label(
            win, text=title,
            fg="white", bg="#071426"
        ).pack()

        entry = tk.Entry(win, font=("Arial", 13))
        entry.pack(pady=5)
        entries.append(entry)

    tree = ttk.Treeview(
        win, columns=("Name", "Roll", "Class"),
        show="headings"
    )

    for col in ("Name", "Roll", "Class"):
        tree.heading(col, text=col)
        tree.column(col, width=160)

    tree.pack(fill="x", padx=20, pady=15)

    for s in students:
        tree.insert("", "end", values=(s["name"], s["roll"], s["class"]))

    def add():
        name, roll, cls = [e.get().strip() for e in entries]

        if not name or not roll or not cls:
            messagebox.showwarning("Warning", "Fill all details!")
            return

        if any(s["roll"] == roll for s in students):
            messagebox.showwarning("Warning", "Roll number already exists!")
            return

        students.append({
            "name": name,
            "roll": roll,
            "class": cls,
            "marks": None
        })

        tree.insert("", "end", values=(name, roll, cls))
        total_label.config(text=str(len(students)))

        for e in entries:
            e.delete(0, tk.END)

        update_dashboard()
        messagebox.showinfo("Success", "Student Added!")

    tk.Button(
        win, text="ADD STUDENT",
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=add
    ).pack(pady=10)

# Marks Management
def marks_window():
    win = tk.Toplevel(root)
    win.title("Marks Management")
    win.geometry("600x550")
    win.configure(bg="#071426")

    tk.Label(
        win, text="MARKS & RESULTS",
        font=("Arial", 21, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    tk.Label(
        win, text="Select Student",
        fg="white", bg="#071426"
    ).pack()

    selected = tk.StringVar()

    combo = ttk.Combobox(
        win, textvariable=selected,
        state="readonly", width=35
    )
    combo["values"] = [
        s["roll"] + " - " + s["name"] for s in students
    ]
    combo.pack(pady=10)

    tk.Label(
        win, text="Enter Marks (0-100)",
        fg="white", bg="#071426"
    ).pack()

    marks_entry = tk.Entry(win, font=("Arial", 13))
    marks_entry.pack(pady=10)

    def save_marks():
        roll = selected.get().split(" - ")[0] if selected.get() else ""
        student = next(
            (s for s in students if s["roll"] == roll),
            None
        )

        if student is None:
            messagebox.showwarning("Warning", "Select a student!")
            return

        try:
            marks = float(marks_entry.get())

            if not 0 <= marks <= 100:
                raise ValueError

        except ValueError:
            messagebox.showerror("Error", "Enter marks between 0 and 100!")
            return

        student["marks"] = marks
        update_dashboard()

        messagebox.showinfo("Success", "Marks Saved Successfully!")

    tk.Button(
        win, text="SAVE MARKS",
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=save_marks
    ).pack(pady=15)

# Grade System
def get_grade(marks):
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

# AI Performance Analysis
def performance_analysis():
    win = tk.Toplevel(root)
    win.title("AI Performance Analytics")
    win.geometry("850x600")
    win.configure(bg="#071426")

    tk.Label(
        win, text="AI STUDENT PERFORMANCE ANALYSIS",
        font=("Arial", 20, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    table = ttk.Treeview(
        win,
        columns=("Name", "Roll", "Marks", "Grade", "Analysis"),
        show="headings"
    )

    for col in ("Name", "Roll", "Marks", "Grade", "Analysis"):
        table.heading(col, text=col)
        table.column(col, width=140)

    table.pack(fill="both", expand=True, padx=20, pady=15)

    ranked = sorted(
        [s for s in students if s["marks"] is not None],
        key=lambda s: s["marks"],
        reverse=True
    )

    for s in ranked:
        m = s["marks"]

        if m >= 80:
            remark = "Excellent"
        elif m >= 60:
            remark = "Good Progress"
        elif m >= 40:
            remark = "Needs Practice"
        else:
            remark = "Extra Support"

        table.insert(
            "", "end",
            values=(
                s["name"], s["roll"],
                str(m), get_grade(m), remark
            )
        )

    if not ranked:
        messagebox.showinfo(
            "Information", "Please add student marks first."
        )

# Attendance
def attendance_window():
    win = tk.Toplevel(root)
    win.title("Attendance Management")
    win.geometry("650x550")
    win.configure(bg="#071426")

    tk.Label(
        win, text="ATTENDANCE MANAGEMENT",
        font=("Arial", 20, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    combo = ttk.Combobox(
        win, state="readonly", width=35,
        values=[s["roll"] + " - " + s["name"] for s in students]
    )
    combo.pack(pady=15)

    status = tk.StringVar(value="Present")

    for value in ("Present", "Absent"):
        tk.Radiobutton(
            win, text=value, variable=status,
            value=value, fg="white",
            bg="#071426", selectcolor="#16324F"
        ).pack()

    def mark():
        if not combo.get():
            messagebox.showwarning("Warning", "Select student!")
            return

        roll = combo.get().split(" - ")[0]
        attendance[roll] = status.get()
        update_dashboard()

        messagebox.showinfo("Success", "Attendance Saved!")

    tk.Button(
        win, text="SAVE ATTENDANCE",
        bg="#1677B8", fg="white",
        command=mark
    ).pack(pady=15)

# Dashboard Update
def update_dashboard():
    total_label.config(text=str(len(students)))

    scored = [
        s["marks"] for s in students
        if s["marks"] is not None
    ]

    if scored:
        avg_label.config(text=f"{sum(scored)/len(scored):.1f}%")
        top_label.config(text=f"{max(scored):.1f}")
    else:
        avg_label.config(text="0%")
        top_label.config(text="0")

    attendance_label.config(
        text=str(sum(1 for v in attendance.values() if v == "Present"))
    )

# Student Ranking
def ranking_window():
    win = tk.Toplevel(root)
    win.title("Student Ranking")
    win.geometry("600x500")
    win.configure(bg="#071426")

    tk.Label(
        win, text="STUDENT RANKING",
        font=("Arial", 21, "bold"),
        fg="#38BDF8", bg="#071426"
    ).pack(pady=20)

    ranked = sorted(
        [s for s in students if s["marks"] is not None],
        key=lambda s: s["marks"],
        reverse=True
    )

    for i, s in enumerate(ranked, start=1):
        tk.Label(
            win,
            text=f"Rank {i} | {s['name']} | {s['marks']}%",
            font=("Arial", 13, "bold"),
            fg="white", bg="#16324F",
            width=45, pady=10
        ).pack(pady=5)

    if not ranked:
        tk.Label(
            win, text="No marks available yet.",
            fg="white", bg="#071426"
        ).pack(pady=20)

# Main Buttons
tk.Label(
    root, text="MANAGEMENT MODULES",
    font=("Arial", 17, "bold"),
    fg="white", bg="#071426"
).pack(pady=20)

buttons = [
    ("Student Management", student_window),
    ("Attendance Management", attendance_window),
    ("Marks & Results", marks_window),
    ("AI Performance Analysis", performance_analysis),
    ("Student Ranking", ranking_window)
]

panel = tk.Frame(root, bg="#071426")
panel.pack()

for i, (title, action) in enumerate(buttons):
    tk.Button(
        panel, text=title,
        width=28, height=2,
        bg="#1677B8", fg="white",
        font=("Arial", 12, "bold"),
        command=action
    ).grid(row=i//2, column=i%2, padx=12, pady=10)

tk.Label(
    root,
    text="Smart Education | AI Analytics | Better Learning",
    font=("Arial", 11),
    fg="#94A3B8", bg="#071426"
).pack(side="bottom", pady=15)

root.mainloop()
