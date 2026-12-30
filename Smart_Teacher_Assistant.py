
# Student Management Module

students = []

def student_management():
    win = tk.Toplevel(root)
    win.title("Student Management")
    win.geometry("650x550")
    win.configure(bg="#071426")

    tk.Label(
        win,
        text="STUDENT MANAGEMENT",
        font=("Arial", 20, "bold"),
        fg="#38BDF8",
        bg="#071426"
    ).pack(pady=20)

    tk.Label(win, text="Student Name",
             fg="white", bg="#071426").pack()

    name_entry = tk.Entry(win, font=("Arial", 13))
    name_entry.pack(pady=5)

    tk.Label(win, text="Roll Number",
             fg="white", bg="#071426").pack()

    roll_entry = tk.Entry(win, font=("Arial", 13))
    roll_entry.pack(pady=5)

    tk.Label(win, text="Class",
             fg="white", bg="#071426").pack()

    class_entry = tk.Entry(win, font=("Arial", 13))
    class_entry.pack(pady=5)

    student_list = tk.Listbox(
        win, width=55, height=12,
        font=("Arial", 11)
    )
    student_list.pack(pady=15)

    def add_student():
        name = name_entry.get().strip()
        roll = roll_entry.get().strip()
        cls = class_entry.get().strip()

        if not name or not roll or not cls:
            messagebox.showwarning(
                "Warning", "Please fill all details!"
            )
            return

        if any(s[1] == roll for s in students):
            messagebox.showwarning(
                "Warning", "Roll number already exists!"
            )
            return

        students.append((name, roll, cls))

        student_list.insert(
            tk.END,
            f"{name} | Roll: {roll} | Class: {cls}"
        )

        name_entry.delete(0, tk.END)
        roll_entry.delete(0, tk.END)
        class_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success", "Student Added Successfully!"
        )

    tk.Button(
        win,
        text="ADD STUDENT",
        font=("Arial", 12, "bold"),
        bg="#1677B8",
        fg="white",
        command=add_student
    ).pack(pady=10)

# Connect dashboard button
