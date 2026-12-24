import tkinter as tk
from tkinter import messagebox
import json
import os

def student_registration():
    name = name_entry.get()
    age = age_entry.get()
    email = email_entry.get()

    if not name or not age or not email:
        messagebox.showerror("Error", "Please fill in all fields.")
        return

    student_data = {
        "name": name,
        "age": age,
        "email": email
    }

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            data = json.load(file)
    else:
        data = []

    data.append(student_data)

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

    messagebox.showinfo("Success", "Student registered successfully!")
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

def update_student():
    name = name_entry.get()
    age = age_entry.get()
    email = email_entry.get()

    if not name or not age or not email:
        messagebox.showerror("Error", "Please fill in all fields.")
        return

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            data = json.load(file)
    else:
        messagebox.showerror("Error", "No student records found.")
        return

    for student in data:
        if student["name"] == name:
            student["age"] = age
            student["email"] = email
            break
    else:
        messagebox.showerror("Error", "Student not found.")
        return

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

    messagebox.showinfo("Success", "Student updated successfully!")
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

def delete_student():
    name = name_entry.get()

    if not name:
        messagebox.showerror("Error", "Please enter the student's name.")
        return

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            data = json.load(file)
    else:
        messagebox.showerror("Error", "No student records found.")
        return

    for i, student in enumerate(data):
        if student["name"] == name:
            del data[i]
            break
    else:
        messagebox.showerror("Error", "Student not found.")
        return

    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)

    messagebox.showinfo("Success", "Student deleted successfully!")
    name_entry.delete(0, tk.END)

def search_student():
    name = name_entry.get()

    if not name:
        messagebox.showerror("Error", "Please enter the student's name.")
        return

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            data = json.load(file)
    else:
        messagebox.showerror("Error", "No student records found.")
        return

    for student in data:
        if student["name"] == name:
            messagebox.showinfo("Student Found", f"Name: {student['name']}\nAge: {student['age']}\nEmail: {student['email']}")
            return

    messagebox.showerror("Error", "Student not found.")

def attendance():
    name = name_entry.get()

    if not name:
        messagebox.showerror("Error", "Please enter the student's name.")
        return

    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            data = json.load(file)
    else:
        messagebox.showerror("Error", "No student records found.")
        return

    for student in data:
        if student["name"] == name:
            messagebox.showinfo("Attendance", f"{student['name']} is present.")
            return

    messagebox.showerror("Error", "Student not found.")