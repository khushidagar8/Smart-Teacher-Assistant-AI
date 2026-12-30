
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import date

DATA_FILE = "teacher_premium_v6.json"
SUBJECTS = ["Python", "Mathematics", "English", "Chemistry", "Electronics"]

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except:
            pass
    return {"students": {}, "attendance": {}, "marks": {}}

data = load_data()

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def grade(percent):
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 40:
        return "D"
    return "Fail"

root = tk.Tk()
root.title("Smart Teacher Assistant - Premium V6")
root.geometry("1150x720")
root.configure(bg="#101827")

# ---------- LOGIN ----------
def login():
    if username.get() == "teacher" and password.get() == "1234":
        login_frame.destroy()
        main_dashboard()
    else:
        messagebox.showerror("Login Failed", "Incorrect username or password")

login_frame = tk.Frame(root, bg="#101827")
login_frame.pack(expand=True)

tk.Label(login_frame, text="SMART TEACHER ASSISTANT",
         font=("Arial", 24, "bold"), fg="#38BDF8",
         bg="#101827").pack(pady=20)

tk.Label(login_frame, text="Teacher Login",
         font=("Arial", 16), fg="white",
         bg="#101827").pack(pady=10)

username = tk.Entry(login_frame, font=("Arial", 13))
username.pack(pady=8)
username.insert(0, "teacher")

password = tk.Entry(login_frame, font=("Arial", 13), show="*")
password.pack(pady=8)
password.insert(0, "1234")

tk.Button(login_frame, text="LOGIN", command=login,
          bg="#0284C7", fg="white",
          font=("Arial", 12, "bold"),
          width=18).pack(pady=20)

# ---------- DASHBOARD ----------
def main_dashboard():
    header = tk.Frame(root, bg="#0B1220", height=65)
    header.pack(fill="x")

    tk.Label(header, text="SMART TEACHER ASSISTANT | PREMIUM V6",
             font=("Arial", 18, "bold"),
             fg="#38BDF8", bg="#0B1220").pack(pady=15)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=12, pady=12)

    students_tab = tk.Frame(notebook, bg="#101827")
    attendance_tab = tk.Frame(notebook, bg="#101827")
    marks_tab = tk.Frame(notebook, bg="#101827")
    analytics_tab = tk.Frame(notebook, bg="#101827")
    report_tab = tk.Frame(notebook, bg="#101827")

    notebook.add(students_tab, text="Students")
    notebook.add(attendance_tab, text="Attendance")
    notebook.add(marks_tab, text="Marks")
    notebook.add(analytics_tab, text="Analytics")
    notebook.add(report_tab, text="Report Card")

    # ---------- STUDENT MANAGEMENT ----------
    tk.Label(students_tab, text="STUDENT MANAGEMENT",
             font=("Arial", 17, "bold"),
             fg="#38BDF8", bg="#101827").pack(pady=12)

    form = tk.Frame(students_tab, bg="#101827")
    form.pack(pady=8)

    entries = {}
    fields = ["Roll Number", "Student Name", "Class", "Email"]

    for i, field in enumerate(fields):
        tk.Label(form, text=field, fg="white",
                 bg="#101827").grid(row=i, column=0, padx=10, pady=7)
        e = tk.Entry(form, width=30)
        e.grid(row=i, column=1, padx=10, pady=7)
        entries[field] = e

    columns = ("Roll", "Name", "Class", "Email")
    tree = ttk.Treeview(students_tab, columns=columns,
                        show="headings", height=10)

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=180)

    tree.pack(fill="x", padx=20, pady=10)

    def refresh_students():
        tree.delete(*tree.get_children())
        for roll, student in data["students"].items():
            tree.insert("", "end", values=(
                roll, student["name"],
                student["class"], student["email"]
            ))

    def add_student():
        roll = entries["Roll Number"].get().strip()
        name = entries["Student Name"].get().strip()
        cls = entries["Class"].get().strip()
        email = entries["Email"].get().strip()

        if not roll or not name or not cls:
            messagebox.showwarning("Missing Data",
                                   "Roll, Name and Class are required.")
            return

        if roll in data["students"]:
            messagebox.showerror("Error", "Roll number already exists.")
            return

        data["students"][roll] = {
            "name": name, "class": cls, "email": email
        }
        save_data()
        refresh_students()
        clear_entries()
        update_dashboard()

    def clear_entries():
        for e in entries.values():
            e.delete(0, tk.END)

    def select_student(event):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0], "values")
        for key, value in zip(fields, values):
            entries[key].delete(0, tk.END)
            entries[key].insert(0, value)

    def update_student():
        roll = entries["Roll Number"].get().strip()
        if roll not in data["students"]:
            messagebox.showerror("Error", "Student roll not found.")
            return
        data["students"][roll] = {
            "name": entries["Student Name"].get().strip(),
            "class": entries["Class"].get().strip(),
            "email": entries["Email"].get().strip()
        }
        save_data()
        refresh_students()
        clear_entries()
        messagebox.showinfo("Updated", "Student details updated.")

    def delete_student():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Select Student",
                                   "Please select a student.")
            return
        roll = str(tree.item(selected[0], "values")[0])
        if messagebox.askyesno("Confirm", "Delete this student?"):
            del data["students"][roll]
            data["marks"].pop(roll, None)
            for day in data["attendance"].values():
                day.pop(roll, None)
            save_data()
            refresh_students()
            update_dashboard()

    tree.bind("<<TreeviewSelect>>", select_student)

    buttons = tk.Frame(students_tab, bg="#101827")
    buttons.pack(pady=5)

    tk.Button(buttons, text="Add Student", command=add_student,
              bg="#0284C7", fg="white", width=15).pack(side="left", padx=5)
    tk.Button(buttons, text="Update Student", command=update_student,
              bg="#16A34A", fg="white", width=15).pack(side="left", padx=5)
    tk.Button(buttons, text="Delete Student", command=delete_student,
              bg="#DC2626", fg="white", width=15).pack(side="left", padx=5)
    tk.Button(buttons, text="Clear", command=clear_entries,
              bg="#475569", fg="white", width=12).pack(side="left", padx=5)

    # ---------- ATTENDANCE ----------
    tk.Label(attendance_tab, text="DATE-WISE ATTENDANCE",
             font=("Arial", 17, "bold"),
             fg="#38BDF8", bg="#101827").pack(pady=15)

    tk.Label(attendance_tab, text="Date (YYYY-MM-DD)",
             fg="white", bg="#101827").pack()
    attendance_date = tk.Entry(attendance_tab, width=20)
    attendance_date.pack(pady=5)
    attendance_date.insert(0, str(date.today()))

    attendance_roll = tk.Entry(attendance_tab, width=25)
    attendance_roll.pack(pady=8)
    attendance_roll.insert(0, "Enter Roll Number")

    attendance_status = tk.StringVar(value="Present")
    ttk.Combobox(attendance_tab, textvariable=attendance_status,
                 values=["Present", "Absent", "Leave"],
                 state="readonly", width=22).pack(pady=5)

    attendance_list = tk.Text(attendance_tab, height=13, width=65)
    attendance_list.pack(pady=12)

    def mark_attendance():
        day = attendance_date.get().strip()
        roll = attendance_roll.get().strip()

        try:
            date.fromisoformat(day)
        except ValueError:
            messagebox.showerror("Invalid Date", "Use YYYY-MM-DD format.")
            return

        if roll not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return

        data["attendance"].setdefault(day, {})
        data["attendance"][day][roll] = attendance_status.get()
        save_data()
        show_attendance()

    def show_attendance():
        attendance_list.delete("1.0", tk.END)
        day = attendance_date.get().strip()
        records = data["attendance"].get(day, {})
        attendance_list.insert(tk.END, f"Attendance for {day}\n\n")
        for roll, status in records.items():
            name = data["students"].get(roll, {}).get("name", "Unknown")
            attendance_list.insert(
                tk.END, f"{roll} | {name} | {status}\n"
            )

    tk.Button(attendance_tab, text="Mark Attendance",
              command=mark_attendance, bg="#0284C7",
              fg="white").pack(pady=5)
    tk.Button(attendance_tab, text="View Date Attendance",
              command=show_attendance, bg="#16A34A",
              fg="white").pack(pady=5)

    # ---------- MARKS ----------
    tk.Label(marks_tab, text="SUBJECT-WISE MARKS",
             font=("Arial", 17, "bold"),
             fg="#38BDF8", bg="#101827").pack(pady=15)

    mark_roll = tk.Entry(marks_tab, width=25)
    mark_roll.pack(pady=8)
    mark_roll.insert(0, "Enter Roll Number")

    subject_var = tk.StringVar(value=SUBJECTS[0])
    ttk.Combobox(marks_tab, textvariable=subject_var,
                 values=SUBJECTS, state="readonly",
                 width=22).pack(pady=8)

    mark_entry = tk.Entry(marks_tab, width=25)
    mark_entry.pack(pady=8)
    mark_entry.insert(0, "Enter Marks (0-100)")

    marks_output = tk.Text(marks_tab, height=13, width=65)
    marks_output.pack(pady=10)

    def save_marks():
        roll = mark_roll.get().strip()
        if roll not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return
        try:
            score = float(mark_entry.get())
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Marks",
                                 "Enter marks between 0 and 100.")
            return

        data["marks"].setdefault(roll, {})
        data["marks"][roll][subject_var.get()] = score
        save_data()
        show_marks()

    def show_marks():
        marks_output.delete("1.0", tk.END)
        roll = mark_roll.get().strip()
        if roll not in data["students"]:
            marks_output.insert(tk.END, "Enter a valid roll number.")
            return

        records = data["marks"].get(roll, {})
        marks_output.insert(tk.END, "SUBJECT REPORT\n\n")
        total = 0
        count = 0

        for subject, score in records.items():
            marks_output.insert(tk.END, f"{subject}: {score}/100\n")
            total += score
            count += 1

        if count:
            percent = total / count
            marks_output.insert(
                tk.END, f"\nAverage: {percent:.2f}%\nGrade: {grade(percent)}"
            )
        else:
            marks_output.insert(tk.END, "\nNo marks recorded.")

    tk.Button(marks_tab, text="Save Marks", command=save_marks,
              bg="#0284C7", fg="white").pack(pady=5)
    tk.Button(marks_tab, text="View Marks", command=show_marks,
              bg="#16A34A", fg="white").pack(pady=5)

    # ---------- ANALYTICS ----------
    tk.Label(analytics_tab, text="CLASS PERFORMANCE ANALYTICS",
             font=("Arial", 17, "bold"),
             fg="#38BDF8", bg="#101827").pack(pady=15)

    stats_label = tk.Label(analytics_tab, font=("Arial", 12),
                           fg="white", bg="#101827")
    stats_label.pack(pady=5)

    chart = tk.Canvas(analytics_tab, width=750, height=350,
                      bg="#F1F5F9", highlightthickness=0)
    chart.pack(pady=15)

    def update_dashboard():
        total_students = len(data["students"])
        stats_label.config(
            text=f"Total Students: {total_students}   |   "
                 f"Students With Marks: {len(data['marks'])}"
        )
        chart.delete("all")
        chart.create_text(375, 20, text="Student Average Marks",
                          font=("Arial", 15, "bold"), fill="#0F172A")

        records = []
        for roll, student in data["students"].items():
            scores = list(data["marks"].get(roll, {}).values())
            if scores:
                records.append((student["name"], sum(scores)/len(scores)))

        if not records:
            chart.create_text(375, 170, text="Add student marks to view graph",
                              font=("Arial", 13), fill="#475569")
            return

        records.sort(key=lambda x: x[1], reverse=True)
        for i, (name, average) in enumerate(records[:8]):
            y = 65 + i * 34
            chart.create_text(95, y + 10, text=name[:13],
                              fill="#0F172A", anchor="e")
            chart.create_rectangle(110, y, 110 + average * 5, y + 20,
                                   fill="#0284C7", outline="")
            chart.create_text(120 + average * 5, y + 10,
                              text=f"{average:.1f}%",
                              fill="#0F172A", anchor="w")

    # ---------- REPORT CARD ----------
    tk.Label(report_tab, text="STUDENT REPORT CARD",
             font=("Arial", 17, "bold"),
             fg="#38BDF8", bg="#101827").pack(pady=15)

    report_roll = tk.Entry(report_tab, width=25)
    report_roll.pack(pady=8)
    report_roll.insert(0, "Enter Roll Number")

    report_text = tk.Text(report_tab, height=20, width=75)
    report_text.pack(pady=10)

    def generate_report():
        roll = report_roll.get().strip()
        student = data["students"].get(roll)

        if not student:
            messagebox.showerror("Error", "Student not found.")
            return

        scores = data["marks"].get(roll, {})
        report_text.delete("1.0", tk.END)
        report_text.insert(tk.END, "SMART TEACHER ASSISTANT\n")
        report_text.insert(tk.END, "STUDENT PERFORMANCE REPORT\n")
        report_text.insert(tk.END, "-" * 45 + "\n")
        report_text.insert(tk.END, f"Name: {student['name']}\n")
        report_text.insert(tk.END, f"Roll: {roll}\n")
        report_text.insert(tk.END, f"Class: {student['class']}\n")
        report_text.insert(tk.END, f"Email: {student['email']}\n\n")
        report_text.insert(tk.END, "SUBJECT MARKS\n")

        total = 0
        for subject, score in scores.items():
            report_text.insert(tk.END, f"{subject}: {score}/100\n")
            total += score

        if scores:
            average = total / len(scores)
            report_text.insert(
                tk.END, f"\nAverage: {average:.2f}%\nGrade: {grade(average)}"
            )
        else:
            report_text.insert(tk.END, "\nNo marks available.")

        report_text.insert(tk.END, "\n\nGenerated by Smart Teacher Assistant V6")

    def export_report():
        content = report_text.get("1.0", tk.END).strip()
        if not content:
            messagebox.showwarning("Report", "Generate a report first.")
            return
        roll = report_roll.get().strip()
        filename = f"Teacher_Report_{roll}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Exported", f"Report saved as {filename}")

    tk.Button(report_tab, text="Generate Report",
              command=generate_report, bg="#0284C7",
              fg="white").pack(pady=5)
    tk.Button(report_tab, text="Export Report",
              command=export_report, bg="#16A34A",
              fg="white").pack(pady=5)

    refresh_students()
    update_dashboard()

root.mainloop()
