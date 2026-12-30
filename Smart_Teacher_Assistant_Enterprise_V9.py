
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import shutil
from datetime import date

DATA_FILE = "teacher_enterprise_v9.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                result = json.load(file)
                for key in ["students", "teachers", "attendance",
                            "results", "homework", "fees", "notices"]:
                    result.setdefault(key, {})
                return result
        except:
            pass

    return {
        "students": {},
        "teachers": {},
        "attendance": {},
        "results": {},
        "homework": {},
        "fees": {},
        "notices": {}
    }

data = load_data()

def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

root = tk.Tk()
root.title("Smart Teacher Assistant - Enterprise V9")
root.geometry("1250x760")
root.minsize(1050, 650)
root.configure(bg="#F1F5F9")

BLUE = "#123B68"
DARK = "#10243A"
LIGHT = "#EAF2FA"
WHITE = "#FFFFFF"
GREEN = "#15803D"
RED = "#DC2626"

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=27, font=("Arial", 10))
style.configure("Treeview.Heading", font=("Arial", 10, "bold"),
                background="#DCE8F5", foreground=DARK)

sidebar = tk.Frame(root, bg=DARK, width=225)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

main = tk.Frame(root, bg="#F1F5F9")
main.pack(side="right", fill="both", expand=True)

content = tk.Frame(main, bg="#F1F5F9")
content.pack(fill="both", expand=True, padx=20, pady=15)

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()

def title(text):
    tk.Label(content, text=text, font=("Arial", 21, "bold"),
             bg="#F1F5F9", fg=DARK).pack(anchor="w", pady=(5, 18))

def entry_field(parent, label):
    frame = tk.Frame(parent, bg="#F1F5F9")
    frame.pack(anchor="w", pady=5)
    tk.Label(frame, text=label, width=18, anchor="w",
             bg="#F1F5F9", fg=DARK).pack(side="left")
    entry = tk.Entry(frame, width=35, font=("Arial", 10))
    entry.pack(side="left")
    return entry

def make_button(parent, text, command, color=BLUE):
    return tk.Button(parent, text=text, command=command,
                     bg=color, fg=WHITE, relief="flat",
                     font=("Arial", 10, "bold"), padx=12, pady=7)

def make_table(parent, columns, height=12):
    frame = tk.Frame(parent, bg="#F1F5F9")
    frame.pack(fill="both", expand=True, pady=12)

    tree = ttk.Treeview(frame, columns=columns,
                        show="headings", height=height)

    for column in columns:
        tree.heading(column, text=column)
        tree.column(column, width=145, anchor="center")

    scroll = ttk.Scrollbar(frame, orient="vertical",
                           command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    tree.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    return tree

def show_dashboard():
    clear_content()
    title("Enterprise Dashboard")

    cards = tk.Frame(content, bg="#F1F5F9")
    cards.pack(fill="x", pady=12)

    values = [
        ("Students", len(data["students"])),
        ("Teachers", len(data["teachers"])),
        ("Homework", len(data["homework"])),
        ("Notices", len(data["notices"]))
    ]

    for label, value in values:
        card = tk.Frame(cards, bg=WHITE, padx=20, pady=20,
                        highlightbackground="#D5DFEA",
                        highlightthickness=1)
        card.pack(side="left", fill="x", expand=True, padx=7)
        tk.Label(card, text=label, bg=WHITE, fg="#64748B",
                 font=("Arial", 11)).pack()
        tk.Label(card, text=str(value), bg=WHITE, fg=BLUE,
                 font=("Arial", 25, "bold")).pack(pady=5)

    tk.Label(content, text="Today's Overview",
             font=("Arial", 16, "bold"),
             bg="#F1F5F9", fg=DARK).pack(anchor="w", pady=20)

    today = str(date.today())
    present = sum(
        1 for status in data["attendance"].get(today, {}).values()
        if status == "Present"
    )
    absent = sum(
        1 for status in data["attendance"].get(today, {}).values()
        if status == "Absent"
    )

    info = (
        f"Date: {today}\n\n"
        f"Present Today: {present}\n\n"
        f"Absent Today: {absent}\n\n"
        f"Students With Results: {len(data['results'])}\n\n"
        f"Fee Records: {len(data['fees'])}"
    )

    tk.Label(content, text=info, bg=WHITE, fg=DARK,
             font=("Arial", 13), justify="left",
             padx=25, pady=20).pack(anchor="w", fill="x")

def show_students():
    clear_content()
    title("Student Management")

    roll = entry_field(content, "Roll Number")
    name = entry_field(content, "Student Name")
    cls = entry_field(content, "Class")
    email = entry_field(content, "Email")

    table = make_table(content, ("Roll", "Name", "Class", "Email"))

    def refresh():
        table.delete(*table.get_children())
        for key, student in data["students"].items():
            table.insert("", "end", values=(
                key, student["name"], student["class"],
                student["email"]
            ))

    def add():
        key = roll.get().strip()
        student_name = name.get().strip()
        student_class = cls.get().strip()

        if not key or not student_name or not student_class:
            messagebox.showwarning("Missing", "Fill required fields.")
            return

        if key in data["students"]:
            messagebox.showerror("Duplicate", "Roll already exists.")
            return

        data["students"][key] = {
            "name": student_name,
            "class": student_class,
            "email": email.get().strip()
        }
        save_data()
        refresh()
        show_dashboard()

    def delete():
        selected = table.selection()
        if not selected:
            messagebox.showwarning("Select", "Select a student first.")
            return

        key = str(table.item(selected[0], "values")[0])
        if messagebox.askyesno("Confirm", "Delete student?"):
            del data["students"][key]
            save_data()
            refresh()
            show_dashboard()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Add Student", add).pack(side="left", padx=5)
    make_button(buttons, "Delete Selected", delete, RED).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)

    refresh()

def show_teachers():
    clear_content()
    title("Teacher Directory")

    tid = entry_field(content, "Teacher ID")
    name = entry_field(content, "Teacher Name")
    subject = entry_field(content, "Subject")

    table = make_table(content, ("ID", "Teacher Name", "Subject"))

    def refresh():
        table.delete(*table.get_children())
        for key, teacher in data["teachers"].items():
            table.insert("", "end", values=(
                key, teacher["name"], teacher["subject"]
            ))

    def add():
        key = tid.get().strip()
        teacher_name = name.get().strip()
        sub = subject.get().strip()

        if not key or not teacher_name or not sub:
            messagebox.showwarning("Missing", "Fill all fields.")
            return
        if key in data["teachers"]:
            messagebox.showerror("Duplicate", "Teacher ID exists.")
            return

        data["teachers"][key] = {
            "name": teacher_name, "subject": sub
        }
        save_data()
        refresh()
        show_dashboard()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Add Teacher", add).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)
    refresh()

def show_attendance():
    clear_content()
    title("Attendance Management")

    day = entry_field(content, "Date YYYY-MM-DD")
    day.insert(0, str(date.today()))
    roll = entry_field(content, "Student Roll")

    status = tk.StringVar(value="Present")
    frame = tk.Frame(content, bg="#F1F5F9")
    frame.pack(anchor="w", pady=8)

    ttk.Combobox(frame, textvariable=status,
                 values=["Present", "Absent", "Leave"],
                 state="readonly", width=30).pack()

    table = make_table(content, ("Date", "Roll", "Student", "Status"))

    def refresh():
        table.delete(*table.get_children())
        for record_date, records in data["attendance"].items():
            for key, value in records.items():
                student = data["students"].get(key, {})
                table.insert("", "end", values=(
                    record_date, key, student.get("name", "Unknown"), value
                ))

    def mark():
        key = roll.get().strip()
        record_date = day.get().strip()

        try:
            date.fromisoformat(record_date)
        except ValueError:
            messagebox.showerror("Date", "Use YYYY-MM-DD.")
            return

        if key not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return

        data["attendance"].setdefault(record_date, {})
        data["attendance"][record_date][key] = status.get()
        save_data()
        refresh()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Mark Attendance", mark).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)
    refresh()

def show_results():
    clear_content()
    title("Exam Results")

    roll = entry_field(content, "Student Roll")
    subject = entry_field(content, "Subject")
    marks = entry_field(content, "Marks / 100")

    table = make_table(content, ("Roll", "Subject", "Marks", "Grade"))

    def grade(score):
        if score >= 90:
            return "A+"
        if score >= 80:
            return "A"
        if score >= 70:
            return "B"
        if score >= 60:
            return "C"
        if score >= 40:
            return "D"
        return "Fail"

    def refresh():
        table.delete(*table.get_children())
        for key, subjects in data["results"].items():
            for sub, score in subjects.items():
                table.insert("", "end", values=(
                    key, sub, score, grade(float(score))
                ))

    def add():
        key = roll.get().strip()
        sub = subject.get().strip()

        if key not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return
        if not sub:
            messagebox.showwarning("Subject", "Enter subject.")
            return

        try:
            score = float(marks.get())
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror("Marks", "Enter a number from 0 to 100.")
            return

        data["results"].setdefault(key, {})
        data["results"][key][sub] = score
        save_data()
        refresh()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Save Result", add).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)
    refresh()

def show_homework():
    clear_content()
    title("Homework Tracker")

    cls = entry_field(content, "Class")
    subject = entry_field(content, "Subject")
    task = entry_field(content, "Homework")
    due = entry_field(content, "Due Date")

    table = make_table(content, ("ID", "Class", "Subject", "Homework", "Due Date"))

    def refresh():
        table.delete(*table.get_children())
        for key, item in data["homework"].items():
            table.insert("", "end", values=(
                key, item["class"], item["subject"],
                item["task"], item["due"]
            ))

    def add():
        values = [cls.get().strip(), subject.get().strip(),
                  task.get().strip(), due.get().strip()]
        if not all(values):
            messagebox.showwarning("Missing", "Fill all fields.")
            return

        key = str(len(data["homework"]) + 1)
        data["homework"][key] = {
            "class": values[0], "subject": values[1],
            "task": values[2], "due": values[3]
        }
        save_data()
        refresh()
        show_dashboard()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Add Homework", add).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)
    refresh()

def show_fees():
    clear_content()
    title("Fee Management")

    roll = entry_field(content, "Student Roll")
    amount = entry_field(content, "Fee Amount")

    status = tk.StringVar(value="Paid")
    ttk.Combobox(content, textvariable=status,
                 values=["Paid", "Pending"],
                 state="readonly", width=32).pack(anchor="w", pady=8)

    table = make_table(content, ("Roll", "Student", "Amount", "Status"))

    def refresh():
        table.delete(*table.get_children())
        for key, record in data["fees"].items():
            student = data["students"].get(key, {})
            table.insert("", "end", values=(
                key, student.get("name", "Unknown"),
                record["amount"], record["status"]
            ))

    def add():
        key = roll.get().strip()
        if key not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return
        try:
            value = float(amount.get())
            if value < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Fee", "Enter a valid amount.")
            return

        data["fees"][key] = {
            "amount": value, "status": status.get()
        }
        save_data()
        refresh()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Save Fee Record", add).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)
    refresh()

def show_notices():
    clear_content()
    title("Notice Board")

    heading = entry_field(content, "Notice Title")
    message = entry_field(content, "Notice Message")

    table = make_table(content, ("Title", "Message", "Date"))

    def refresh():
        table.delete(*table.get_children())
        for item in data["notices"].values():
            table.insert("", "end", values=(
                item["title"], item["message"], item["date"]
            ))

    def add():
        t = heading.get().strip()
        msg = message.get().strip()
        if not t or not msg:
            messagebox.showwarning("Missing", "Enter title and message.")
            return

        key = str(len(data["notices"]) + 1)
        data["notices"][key] = {
            "title": t, "message": msg, "date": str(date.today())
        }
        save_data()
        refresh()
        show_dashboard()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Publish Notice", add).pack(side="left", padx=5)
    make_button(buttons, "Refresh", refresh, GREEN).pack(side="left", padx=5)
    refresh()

def backup_data():
    path = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("JSON Files", "*.json")],
        initialfile="Teacher_Data_Backup.json"
    )
    if path:
        save_data()
        shutil.copyfile(DATA_FILE, path)
        messagebox.showinfo("Backup", "Backup created successfully.")

def restore_data():
    path = filedialog.askopenfilename(
        filetypes=[("JSON Files", "*.json")]
    )
    if not path:
        return

    if not messagebox.askyesno(
        "Restore", "Current data will be replaced. Continue?"
    ):
        return

    try:
        with open(path, "r", encoding="utf-8") as file:
            restored = json.load(file)

        required = ["students", "teachers", "attendance",
                    "results", "homework", "fees", "notices"]

        if not all(key in restored for key in required):
            raise ValueError("Backup format is not valid.")

        global data
        data = restored
        save_data()
        messagebox.showinfo("Restore", "Data restored successfully.")
        show_dashboard()
    except Exception as error:
        messagebox.showerror("Restore Error", str(error))

def sidebar_button(text, command):
    tk.Button(sidebar, text=text, command=command,
              bg=DARK, fg=WHITE, activebackground=BLUE,
              activeforeground=WHITE, relief="flat",
              anchor="w", padx=22, pady=13,
              font=("Arial", 11, "bold")).pack(fill="x", padx=5, pady=2)

tk.Label(sidebar, text="SMART TEACHER",
         font=("Arial", 17, "bold"),
         fg="#60C8FF", bg=DARK).pack(pady=(25, 5))

tk.Label(sidebar, text="ENTERPRISE V9",
         font=("Arial", 10, "bold"),
         fg=WHITE, bg=DARK).pack(pady=(0, 25))

sidebar_button("Dashboard", show_dashboard)
sidebar_button("Students", show_students)
sidebar_button("Teachers", show_teachers)
sidebar_button("Attendance", show_attendance)
sidebar_button("Exam Results", show_results)
sidebar_button("Homework", show_homework)
sidebar_button("Fee Management", show_fees)
sidebar_button("Notice Board", show_notices)

tk.Label(sidebar, text="DATA BACKUP",
         fg="#60C8FF", bg=DARK,
         font=("Arial", 10, "bold")).pack(pady=(25, 8))

sidebar_button("Create Backup", backup_data)
sidebar_button("Restore Backup", restore_data)

sidebar_button("Exit", root.destroy)

show_dashboard()
root.mainloop()
