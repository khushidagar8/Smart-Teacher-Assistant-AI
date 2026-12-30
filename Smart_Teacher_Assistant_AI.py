
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Smart Teacher Assistant AI")
root.geometry("1100x700")
root.configure(bg="#071426")

# Header
header = tk.Frame(root, bg="#102A43", height=80)
header.pack(fill="x")

tk.Label(
    header,
    text="SMART TEACHER ASSISTANT AI",
    font=("Arial", 23, "bold"),
    fg="white",
    bg="#102A43"
).pack(pady=22)

# Welcome
tk.Label(
    root,
    text="Welcome to Teacher Dashboard",
    font=("Arial", 22, "bold"),
    fg="#38BDF8",
    bg="#071426"
).pack(pady=25)

# Dashboard cards
card_frame = tk.Frame(root, bg="#071426")
card_frame.pack(pady=20)

def create_card(title, value, column):
    card = tk.Frame(
        card_frame,
        bg="#16324F",
        width=230,
        height=130
    )
    card.grid(row=0, column=column, padx=12)
    card.pack_propagate(False)

    tk.Label(
        card, text=title,
        font=("Arial", 14, "bold"),
        fg="white", bg="#16324F"
    ).pack(pady=18)

    tk.Label(
        card, text=value,
        font=("Arial", 24, "bold"),
        fg="#38BDF8", bg="#16324F"
    ).pack()

create_card("Total Students", "120", 0)
create_card("Attendance", "95%", 1)
create_card("Subjects", "06", 2)
create_card("Assignments", "25", 3)

# Main section
tk.Label(
    root,
    text="Manage Your Classroom",
    font=("Arial", 19, "bold"),
    fg="white",
    bg="#071426"
).pack(pady=30)

def show_message(name):
    messagebox.showinfo(
        "Smart Teacher Assistant",
        name + " Module Coming Soon!"
    )

buttons = [
    "Student Management",
    "Attendance Management",
    "Marks & Results",
    "Homework Management",
    "Performance Analytics",
    "Generate Reports"
]

for i, name in enumerate(buttons):
    tk.Button(
        root,
        text=name,
        font=("Arial", 13, "bold"),
        bg="#1677B8",
        fg="white",
        activebackground="#38BDF8",
        width=25,
        height=2,
        command=lambda n=name: show_message(n)
    ).pack(pady=6)

root.mainloop()
