from tkinter import *
from tkinter import messagebox
from datetime import date
import database

window = Tk()
window.title("Smart Attendance System")
window.geometry("700x500")


def add_student():
    roll = roll_entry.get()
    name = name_entry.get()

    if roll == "" or name == "":
        messagebox.showerror("Error", "Fill all fields")
        return

    database.add_student(roll, name)

    messagebox.showinfo("Success", "Student Added")

    roll_entry.delete(0, END)
    name_entry.delete(0, END)

    show_students()


def show_students():
    student_list.delete(0, END)

    students = database.get_students()

    for student in students:
        student_list.insert(
            END,
            f"{student[0]} | {student[1]} | {student[2]}"
        )


def mark_present():
    selected = student_list.get(ACTIVE)

    if selected:
        student_id = int(selected.split("|")[0])

        database.mark_attendance(
            student_id,
            str(date.today()),
            "Present"
        )

        messagebox.showinfo(
            "Success",
            "Attendance Marked"
        )


Label(window, text="Roll Number").pack()

roll_entry = Entry(window, width=30)
roll_entry.pack()

Label(window, text="Student Name").pack()

name_entry = Entry(window, width=30)
name_entry.pack()

Button(
    window,
    text="Add Student",
    command=add_student
).pack(pady=10)

student_list = Listbox(
    window,
    width=50,
    height=15
)
student_list.pack()

Button(
    window,
    text="Mark Present",
    command=mark_present
).pack(pady=10)

show_students()

window.mainloop()
