import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import date

FILE = "campus_v8_data.json"

def load_data():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {
        "students": {},
        "teachers": {},
        "homework": [],
        "exams": [],
        "notices": [],
        "timetable": []
    }

data = load_data()

def save():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

root = tk.Tk()
root.title("AI Campus Management System V8")
root.geometry("1150x720")
root.configure(bg="#101827")

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=28)
style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

def heading(parent, title):
    tk.Label(parent, text=title, font=("Arial", 17, "bold"),
             fg="#38BDF8", bg="#101827").pack(pady=15)

def make_tree(parent, columns):
    tree = ttk.Treeview(parent, columns=columns, show="headings", height=12)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=170)
    tree.pack(fill="both", expand=True, padx=15, pady=10)
    return tree

def make_entry(parent, label):
    frame = tk.Frame(parent, bg="#101827")
    frame.pack(pady=5)
    tk.Label(frame, text=label, width=18, anchor="w",
             fg="white", bg="#101827").pack(side="left")
    entry = tk.Entry(frame, width=32)
    entry.pack(side="left")
    return entry

def make_button(parent, text, command):
    tk.Button(parent, text=text, command=command,
              bg="#0284C7", fg="white", font=("Arial", 10, "bold"),
              width=17, relief="flat").pack(side="left", padx=5, pady=8)

# LOGIN
login = tk.Frame(root, bg="#101827")
login.pack(expand=True)

tk.Label(login, text="AI CAMPUS MANAGEMENT",
         font=("Arial", 24, "bold"), fg="#38BDF8",
         bg="#101827").pack(pady=20)

tk.Label(login, text="Username: teacher | Password: 1234",
         fg="white", bg="#101827").pack(pady=5)

user = tk.Entry(login, width=30)
user.pack(pady=7)
user.insert(0, "teacher")

pwd = tk.Entry(login, width=30, show="*")
pwd.pack(pady=7)
pwd.insert(0, "1234")

def open_app():
    if user.get() != "teacher" or pwd.get() != "1234":
        messagebox.showerror("Login", "Incorrect login details")
        return

    login.destroy()
    dashboard()

tk.Button(login, text="LOGIN", command=open_app,
          bg="#0284C7", fg="white", width=20).pack(pady=15)

def dashboard():
    top = tk.Frame(root, bg="#0B1220")
    top.pack(fill="x")
    tk.Label(top, text="AI CAMPUS MANAGEMENT SYSTEM",
             font=("Arial", 19, "bold"), fg="#38BDF8",
             bg="#0B1220").pack(pady=15)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    tabs = {}
    for name in ["Dashboard", "Students", "Teachers",
                 "Homework", "Exams", "Notices", "Timetable"]:
        tabs[name] = tk.Frame(notebook, bg="#101827")
        notebook.add(tabs[name], text=name)

    # DASHBOARD
    heading(tabs["Dashboard"], "CAMPUS OVERVIEW")
    stats = tk.Label(tabs["Dashboard"], font=("Arial", 16),
                     fg="white", bg="#101827", justify="left")
    stats.pack(pady=35)

    def update_stats():
        stats.config(text=(
            f"Total Students: {len(data['students'])}\n\n"
            f"Total Teachers: {len(data['teachers'])}\n\n"
            f"Homework Assigned: {len(data['homework'])}\n\n"
            f"Upcoming Exams: {len(data['exams'])}\n\n"
            f"Campus Notices: {len(data['notices'])}\n\n"
            f"Timetable Entries: {len(data['timetable'])}"
        ))

    # STUDENTS
    tab = tabs["Students"]
    heading(tab, "STUDENT MANAGEMENT")
    sroll = make_entry(tab, "Roll Number")
    sname = make_entry(tab, "Student Name")
    sclass = make_entry(tab, "Class")
    semail = make_entry(tab, "Email")
    stree = make_tree(tab, ("Roll", "Name", "Class", "Email"))

    def refresh_students():
        stree.delete(*stree.get_children())
        for roll, s in data["students"].items():
            stree.insert("", "end", values=(
                roll, s["name"], s["class"], s["email"]
            ))

    def add_student():
        roll = sroll.get().strip()
        name = sname.get().strip()
        cls = sclass.get().strip()
        email = semail.get().strip()

        if not roll or not name or not cls:
            messagebox.showwarning("Missing", "Fill required fields")
            return
        if roll in data["students"]:
            messagebox.showerror("Duplicate", "Roll already exists")
            return

        data["students"][roll] = {
            "name": name, "class": cls, "email": email
        }
        save()
        refresh_students()
        update_stats()
        for e in (sroll, sname, sclass, semail):
            e.delete(0, tk.END)

    make_button(tab, "Add Student", add_student)
    make_button(tab, "Refresh", refresh_students)

    # TEACHERS
    tab = tabs["Teachers"]
    heading(tab, "TEACHER MANAGEMENT")
    tid = make_entry(tab, "Teacher ID")
    tname = make_entry(tab, "Teacher Name")
    subject = make_entry(tab, "Subject")
    ttree = make_tree(tab, ("ID", "Name", "Subject"))

    def refresh_teachers():
        ttree.delete(*ttree.get_children())
        for key, t in data["teachers"].items():
            ttree.insert("", "end", values=(key, t["name"], t["subject"]))

    def add_teacher():
        key = tid.get().strip()
        name = tname.get().strip()
        sub = subject.get().strip()
        if not key or not name or not sub:
            messagebox.showwarning("Missing", "Fill all fields")
            return
        if key in data["teachers"]:
            messagebox.showerror("Duplicate", "Teacher ID already exists")
            return

        data["teachers"][key] = {"name": name, "subject": sub}
        save()
        refresh_teachers()
        update_stats()
        for e in (tid, tname, subject):
            e.delete(0, tk.END)

    make_button(tab, "Add Teacher", add_teacher)
    make_button(tab, "Refresh", refresh_teachers)

    # HOMEWORK
    tab = tabs["Homework"]
    heading(tab, "HOMEWORK MANAGEMENT")
    hclass = make_entry(tab, "Class")
    hsubject = make_entry(tab, "Subject")
    htask = make_entry(tab, "Assignment")
    hdate = make_entry(tab, "Due Date")
    htree = make_tree(tab, ("Class", "Subject", "Assignment", "Due Date"))

    def refresh_homework():
        htree.delete(*htree.get_children())
        for h in data["homework"]:
            htree.insert("", "end", values=(
                h["class"], h["subject"], h["task"], h["due"]
            ))

    def add_homework():
        values = [hclass.get().strip(), hsubject.get().strip(),
                  htask.get().strip(), hdate.get().strip()]
        if not all(values):
            messagebox.showwarning("Missing", "Fill all fields")
            return
        data["homework"].append({
            "class": values[0], "subject": values[1],
            "task": values[2], "due": values[3]
        })
        save()
        refresh_homework()
        update_stats()
        for e in (hclass, hsubject, htask, hdate):
            e.delete(0, tk.END)

    make_button(tab, "Add Homework", add_homework)
    make_button(tab, "Refresh", refresh_homework)

    # EXAMS
    tab = tabs["Exams"]
    heading(tab, "EXAM SCHEDULER")
    eclass = make_entry(tab, "Class")
    esubject = make_entry(tab, "Subject")
    edate = make_entry(tab, "Exam Date")
    etree = make_tree(tab, ("Class", "Subject", "Date"))

    def refresh_exams():
        etree.delete(*etree.get_children())
        for e in data["exams"]:
            etree.insert("", "end", values=(
                e["class"], e["subject"], e["date"]
            ))

    def add_exam():
        values = [eclass.get().strip(), esubject.get().strip(),
                  edate.get().strip()]
        if not all(values):
            messagebox.showwarning("Missing", "Fill all fields")
            return
        data["exams"].append({
            "class": values[0], "subject": values[1],
            "date": values[2]
        })
        save()
        refresh_exams()
        update_stats()
        for e in (eclass, esubject, edate):
            e.delete(0, tk.END)

    make_button(tab, "Add Exam", add_exam)
    make_button(tab, "Refresh", refresh_exams)

    # NOTICES
    tab = tabs["Notices"]
    heading(tab, "CAMPUS NOTICE BOARD")
    ntitle = make_entry(tab, "Notice Title")
    nmessage = make_entry(tab, "Message")
    ntree = make_tree(tab, ("Title", "Message", "Date"))

    def refresh_notices():
        ntree.delete(*ntree.get_children())
        for n in data["notices"]:
            ntree.insert("", "end", values=(
                n["title"], n["message"], n["date"]
            ))

    def add_notice():
        title = ntitle.get().strip()
        msg = nmessage.get().strip()
        if not title or not msg:
            messagebox.showwarning("Missing", "Enter title and message")
            return
        data["notices"].append({
            "title": title, "message": msg, "date": str(date.today())
        })
        save()
        refresh_notices()
        update_stats()
        ntitle.delete(0, tk.END)
        nmessage.delete(0, tk.END)

    make_button(tab, "Publish Notice", add_notice)
    make_button(tab, "Refresh", refresh_notices)

    # TIMETABLE
    tab = tabs["Timetable"]
    heading(tab, "CLASS TIMETABLE")
    day = make_entry(tab, "Day")
    period = make_entry(tab, "Period")
    tsubject = make_entry(tab, "Subject")
    tteacher = make_entry(tab, "Teacher")
    ttree = make_tree(tab, ("Day", "Period", "Subject", "Teacher"))

    def refresh_timetable():
        ttree.delete(*ttree.get_children())
        for item in data["timetable"]:
            ttree.insert("", "end", values=(
                item["day"], item["period"],
                item["subject"], item["teacher"]
            ))

    def add_period():
        values = [day.get().strip(), period.get().strip(),
                  tsubject.get().strip(), tteacher.get().strip()]
        if not all(values):
            messagebox.showwarning("Missing", "Fill all fields")
            return
        data["timetable"].append({
            "day": values[0], "period": values[1],
            "subject": values[2], "teacher": values[3]
        })
        save()
        refresh_timetable()
        update_stats()
        for e in (day, period, tsubject, tteacher):
            e.delete(0, tk.END)

    make_button(tab, "Add Period", add_period)
    make_button(tab, "Refresh", refresh_timetable)

    refresh_students()
    refresh_teachers()
    refresh_homework()
    refresh_exams()
    refresh_notices()
    refresh_timetable()
    update_stats()

root.mainloop()
