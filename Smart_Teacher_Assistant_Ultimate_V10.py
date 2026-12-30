
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import csv
import random
from datetime import date

DATA_FILE = "teacher_ultimate_v10.json"
SUBJECTS = ["Python", "Mathematics", "English", "Chemistry", "Electronics"]

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                result = json.load(f)
                for key in ["students", "marks", "attendance",
                            "homework", "questions"]:
                    result.setdefault(key, {})
                return result
        except:
            pass
    return {
        "students": {},
        "marks": {},
        "attendance": {},
        "homework": {},
        "questions": {}
    }

data = load_data()

def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def get_grade(score):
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

root = tk.Tk()
root.title("Smart Teacher Assistant - Ultimate V10")
root.geometry("1250x760")
root.minsize(1050, 650)
root.configure(bg="#F1F5F9")

DARK = "#10243A"
BLUE = "#14558A"
WHITE = "#FFFFFF"
GREEN = "#15803D"
RED = "#DC2626"

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=28)
style.configure("Treeview.Heading",
                background="#DCE8F5",
                font=("Arial", 10, "bold"))

sidebar = tk.Frame(root, bg=DARK, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

main = tk.Frame(root, bg="#F1F5F9")
main.pack(side="right", fill="both", expand=True)

content = tk.Frame(main, bg="#F1F5F9")
content.pack(fill="both", expand=True, padx=20, pady=15)

def clear():
    for widget in content.winfo_children():
        widget.destroy()

def page_title(text):
    tk.Label(content, text=text, font=("Arial", 21, "bold"),
             bg="#F1F5F9", fg=DARK).pack(anchor="w", pady=15)

def make_entry(parent, label):
    frame = tk.Frame(parent, bg="#F1F5F9")
    frame.pack(anchor="w", pady=5)
    tk.Label(frame, text=label, width=19, anchor="w",
             bg="#F1F5F9", fg=DARK).pack(side="left")
    entry = tk.Entry(frame, width=32, font=("Arial", 10))
    entry.pack(side="left")
    return entry

def make_button(parent, text, command, color=BLUE):
    tk.Button(parent, text=text, command=command,
              bg=color, fg=WHITE, relief="flat",
              font=("Arial", 10, "bold"),
              padx=12, pady=7).pack(side="left", padx=5, pady=5)

def make_table(parent, columns, height=12):
    frame = tk.Frame(parent, bg="#F1F5F9")
    frame.pack(fill="both", expand=True, pady=12)
    tree = ttk.Treeview(frame, columns=columns,
                        show="headings", height=height)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=145, anchor="center")
    scroll = ttk.Scrollbar(frame, orient="vertical",
                           command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    tree.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    return tree

# DASHBOARD
def dashboard():
    clear()
    page_title("ULTIMATE V10 | Dashboard")

    cards = tk.Frame(content, bg="#F1F5F9")
    cards.pack(fill="x", pady=15)

    items = [
        ("Students", len(data["students"])),
        ("Subjects", len(SUBJECTS)),
        ("Homework", len(data["homework"])),
        ("Mark Records", len(data["marks"]))
    ]

    for label, value in items:
        card = tk.Frame(cards, bg=WHITE, padx=20, pady=20)
        card.pack(side="left", expand=True, fill="x", padx=7)
        tk.Label(card, text=label, bg=WHITE,
                 fg="#64748B").pack()
        tk.Label(card, text=str(value), bg=WHITE,
                 fg=BLUE, font=("Arial", 24, "bold")).pack(pady=6)

    today = str(date.today())
    present = sum(
        1 for status in data["attendance"].get(today, {}).values()
        if status == "Present"
    )

    tk.Label(content, text="Today's Summary",
             font=("Arial", 16, "bold"),
             bg="#F1F5F9", fg=DARK).pack(anchor="w", pady=15)

    summary = (
        f"Date: {today}\n\n"
        f"Present Students Today: {present}\n\n"
        f"Total Attendance Dates: {len(data['attendance'])}\n\n"
        "Use the sidebar to manage your classroom."
    )

    tk.Label(content, text=summary, bg=WHITE,
             fg=DARK, font=("Arial", 13),
             justify="left", padx=25, pady=25).pack(fill="x")

# STUDENTS
def students_page():
    clear()
    page_title("Student Management")

    roll = make_entry(content, "Roll Number")
    name = make_entry(content, "Student Name")
    cls = make_entry(content, "Class")
    email = make_entry(content, "Email")

    search = make_entry(content, "Search Student")
    table = make_table(content, ("Roll", "Name", "Class", "Email"))

    def refresh():
        table.delete(*table.get_children())
        query = search.get().strip().lower()
        for key, student in data["students"].items():
            text = " ".join([key, student["name"],
                             student["class"], student["email"]]).lower()
            if query in text:
                table.insert("", "end", values=(
                    key, student["name"],
                    student["class"], student["email"]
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
        messagebox.showinfo("Success", "Student added.")
        dashboard()

    def delete():
        selected = table.selection()
        if not selected:
            messagebox.showwarning("Select", "Select a student.")
            return
        key = str(table.item(selected[0], "values")[0])
        if messagebox.askyesno("Confirm", "Delete student?"):
            del data["students"][key]
            data["marks"].pop(key, None)
            for day in data["attendance"].values():
                day.pop(key, None)
            save_data()
            refresh()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Add Student", add)
    make_button(buttons, "Delete Selected", delete, RED)
    make_button(buttons, "Search / Refresh", refresh, GREEN)
    refresh()

# MARKS AND RANKING
def marks_page():
    clear()
    page_title("Marks, Grades & Ranking")

    roll = make_entry(content, "Student Roll")
    subject = make_entry(content, "Subject")
    marks = make_entry(content, "Marks / 100")

    table = make_table(content, ("Roll", "Name", "Subject",
                                 "Marks", "Grade"))

    def refresh():
        table.delete(*table.get_children())
        for key, records in data["marks"].items():
            name = data["students"].get(key, {}).get("name", "Unknown")
            for sub, score in records.items():
                table.insert("", "end", values=(
                    key, name, sub, score, get_grade(float(score))
                ))

    def add():
        key = roll.get().strip()
        sub = subject.get().strip()
        if key not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return
        if not sub:
            messagebox.showwarning("Subject", "Enter a subject.")
            return
        try:
            score = float(marks.get())
            if not 0 <= score <= 100:
                raise ValueError
        except ValueError:
            messagebox.showerror("Marks", "Enter marks from 0 to 100.")
            return

        data["marks"].setdefault(key, {})
        data["marks"][key][sub] = score
        save_data()
        refresh()

    def ranking():
        results = []
        for key, records in data["marks"].items():
            if records:
                average = sum(records.values()) / len(records)
                name = data["students"].get(key, {}).get("name", "Unknown")
                results.append((name, key, average))
        results.sort(key=lambda x: x[2], reverse=True)

        message = "STUDENT RANKING\n\n"
        for i, (name, key, avg) in enumerate(results, 1):
            message += f"{i}. {name} ({key}) - {avg:.2f}%\n"
        messagebox.showinfo("Ranking", message or "No marks available.")

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Save Marks", add)
    make_button(buttons, "Refresh", refresh, GREEN)
    make_button(buttons, "Calculate Ranking", ranking)
    refresh()

# ATTENDANCE
def attendance_page():
    clear()
    page_title("Attendance Management")

    day = make_entry(content, "Date YYYY-MM-DD")
    day.insert(0, str(date.today()))
    roll = make_entry(content, "Student Roll")

    status = tk.StringVar(value="Present")
    ttk.Combobox(content, textvariable=status,
                 values=["Present", "Absent", "Leave"],
                 state="readonly", width=29).pack(anchor="w", pady=8)

    table = make_table(content, ("Date", "Roll", "Name", "Status"))

    def refresh():
        table.delete(*table.get_children())
        for record_day, records in data["attendance"].items():
            for key, value in records.items():
                name = data["students"].get(key, {}).get("name", "Unknown")
                table.insert("", "end", values=(
                    record_day, key, name, value
                ))

    def mark():
        key = roll.get().strip()
        record_day = day.get().strip()
        try:
            date.fromisoformat(record_day)
        except ValueError:
            messagebox.showerror("Date", "Use YYYY-MM-DD.")
            return
        if key not in data["students"]:
            messagebox.showerror("Error", "Student not found.")
            return

        data["attendance"].setdefault(record_day, {})
        data["attendance"][record_day][key] = status.get()
        save_data()
        refresh()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Mark Attendance", mark)
    make_button(buttons, "Refresh", refresh, GREEN)
    refresh()

# ATTENDANCE ANALYTICS
def attendance_analytics():
    clear()
    page_title("Attendance Percentage")

    table = make_table(content, ("Roll", "Student",
                                 "Present", "Total", "Percentage"))

    for key, student in data["students"].items():
        total = 0
        present = 0
        for records in data["attendance"].values():
            if key in records:
                if records[key] in ["Present", "Absent"]:
                    total += 1
                if records[key] == "Present":
                    present += 1

        percentage = (present / total * 100) if total else 0
        table.insert("", "end", values=(
            key, student["name"], present, total,
            f"{percentage:.1f}%"
        ))

# AI TEACHING ASSISTANT
def ai_assistant():
    clear()
    page_title("Smart Teaching Assistant")

    roll = make_entry(content, "Student Roll")
    output = tk.Text(content, height=15, width=80,
                     font=("Arial", 11))
    output.pack(pady=15)

    def analyze():
        key = roll.get().strip()
        student = data["students"].get(key)
        if not student:
            messagebox.showerror("Error", "Student not found.")
            return

        records = data["marks"].get(key, {})
        output.delete("1.0", tk.END)
        output.insert(tk.END, "SMART STUDENT ANALYSIS\n\n")
        output.insert(tk.END, f"Name: {student['name']}\n")
        output.insert(tk.END, f"Roll: {key}\n\n")

        if not records:
            output.insert(tk.END, "No marks available yet.")
            return

        average = sum(records.values()) / len(records)
        output.insert(tk.END, f"Average Score: {average:.2f}%\n")
        output.insert(tk.END, f"Grade: {get_grade(average)}\n\n")

        if average >= 85:
            suggestion = "Excellent performance. Try advanced practice tasks."
        elif average >= 70:
            suggestion = "Good progress. Regular revision can help."
        elif average >= 50:
            suggestion = "Needs more practice and topic-wise revision."
        else:
            suggestion = "Extra support and guided practice are recommended."

        output.insert(tk.END, "Suggested Teaching Action:\n")
        output.insert(tk.END, suggestion + "\n\n")

        for sub, score in records.items():
            if score < 50:
                output.insert(tk.END,
                              f"Focus area: {sub} needs additional practice.\n")

        output.insert(tk.END,
                      "\nNote: These are rule-based suggestions, not an AI diagnosis.")

    make_button(content, "Analyze Student", analyze)
    
# HOMEWORK
def homework_page():
    clear()
    page_title("Homework Management")

    cls = make_entry(content, "Class")
    subject = make_entry(content, "Subject")
    task = make_entry(content, "Homework")
    due = make_entry(content, "Due Date")

    table = make_table(content, ("ID", "Class", "Subject",
                                 "Homework", "Due Date"))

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

        key = str(max([int(x) for x in data["homework"]
                       if x.isdigit()] or [0]) + 1)
        data["homework"][key] = {
            "class": values[0], "subject": values[1],
            "task": values[2], "due": values[3]
        }
        save_data()
        refresh()

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Add Homework", add)
    make_button(buttons, "Refresh", refresh, GREEN)
    refresh()

# QUESTION PAPER GENERATOR
def question_generator():
    clear()
    page_title("Question Paper Generator")

    sub = tk.StringVar(value=SUBJECTS[0])
    ttk.Combobox(content, textvariable=sub, values=SUBJECTS,
                 state="readonly", width=30).pack(anchor="w", pady=8)

    count = tk.StringVar(value="5")
    ttk.Combobox(content, textvariable=count,
                 values=["5", "10", "15", "20"],
                 state="readonly", width=30).pack(anchor="w", pady=8)

    output = tk.Text(content, height=20, width=80)
    output.pack(pady=12)

    question_bank = {
        "Python": [
            "What is Python?",
            "Explain variables with examples.",
            "What is a function?",
            "Explain list and tuple.",
            "What is object-oriented programming?",
            "Explain inheritance.",
            "What is exception handling?",
            "Explain file handling.",
            "What is a dictionary?",
            "What is a loop?"
        ],
        "Mathematics": [
            "Define differentiation.",
            "Explain integration.",
            "What is a matrix?",
            "Define determinant.",
            "Explain partial differentiation.",
            "What is a limit?",
            "Define continuity.",
            "Explain Taylor series.",
            "What is a vector?",
            "Define probability."
        ],
        "English": [
            "What is communication?",
            "Explain paragraph writing.",
            "Define proofreading.",
            "What is skimming?",
            "Explain scanning.",
            "What is a precis?",
            "Define verbal communication.",
            "Explain sentence construction.",
            "What is an essay?",
            "Define non-verbal communication."
        ],
        "Chemistry": [
            "Define spectroscopy.",
            "Explain chemical bonding.",
            "What is pH?",
            "Define catalyst.",
            "Explain electrochemistry.",
            "What is corrosion?",
            "Define polymer.",
            "Explain atomic structure.",
            "What is a solution?",
            "Define oxidation."
        ],
        "Electronics": [
            "State Ohm's law.",
            "Explain KCL.",
            "Explain KVL.",
            "What is a transformer?",
            "Define resonance.",
            "Explain a diode.",
            "What is a transistor?",
            "Define capacitance.",
            "Explain Thevenin theorem.",
            "What is a rectifier?"
        ]
    }

    def generate():
        questions = question_bank[sub.get()]
        number = min(int(count.get()), len(questions))
        selected = random.sample(questions, number)

        output.delete("1.0", tk.END)
        output.insert(tk.END, "SMART TEACHER ASSISTANT\n")
        output.insert(tk.END, "QUESTION PAPER\n")
        output.insert(tk.END, f"Subject: {sub.get()}\n")
        output.insert(tk.END, f"Date: {date.today()}\n")
        output.insert(tk.END, "-" * 45 + "\n\n")

        for i, question in enumerate(selected, 1):
            output.insert(tk.END, f"{i}. {question}\n\n")

    def export():
        text = output.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Empty", "Generate paper first.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Saved", "Question paper exported.")

    buttons = tk.Frame(content, bg="#F1F5F9")
    buttons.pack(anchor="w")
    make_button(buttons, "Generate Paper", generate)
    make_button(buttons, "Export Paper", export, GREEN)

# CSV EXPORT
def export_csv():
    path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")],
        initialfile="Student_Records.csv"
    )
    if not path:
        return

    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Roll", "Name", "Class", "Email"])
            for key, student in data["students"].items():
                writer.writerow([
                    key, student["name"],
                    student["class"], student["email"]
                ])
        messagebox.showinfo("Export", "CSV file exported successfully.")
    except Exception as error:
        messagebox.showerror("Export Error", str(error))

# SIDEBAR
tk.Label(sidebar, text="SMART TEACHER",
         font=("Arial", 17, "bold"),
         fg="#60C8FF", bg=DARK).pack(pady=(25, 5))

tk.Label(sidebar, text="ULTIMATE V10",
         font=("Arial", 10, "bold"),
         fg=WHITE, bg=DARK).pack(pady=(0, 25))

def nav(text, command):
    tk.Button(sidebar, text=text, command=command,
              bg=DARK, fg=WHITE, activebackground=BLUE,
              activeforeground=WHITE, relief="flat",
              anchor="w", padx=18, pady=11,
              font=("Arial", 10, "bold")).pack(fill="x", padx=5, pady=1)

nav("Dashboard", dashboard)
nav("Students", students_page)
nav("Marks & Ranking", marks_page)
nav("Attendance", attendance_page)
nav("Attendance Analytics", attendance_analytics)
nav("AI Teaching Assistant", ai_assistant)
nav("Homework", homework_page)
nav("Question Generator", question_generator)
nav("Export Student CSV", export_csv)
nav("Exit", root.destroy)

dashboard()
root.mainloop()
