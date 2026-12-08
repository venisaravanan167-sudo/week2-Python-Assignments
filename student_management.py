
# STUDENT MANAGEMENT SYSTEM
# Using CSV File Handling

import csv
import os

FILENAME = "students.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll Number", "Name", "Marks"])


# Function to add student
def add_student():
    roll = input("Enter Roll Number: ")

    students = load_students()

    for student in students:
        if student["Roll Number"] == roll:
            print("Roll Number already exists!")
            return

    name = input("Enter Student Name: ")

    try:
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        with open(FILENAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([roll, name, marks])

        print("Student added successfully!")

    except ValueError:
        print("Please enter valid marks!")


# Function to load students
def load_students():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        print("File not found!")
        return []


# Function to display students
def display_students():
    students = load_students()

    if not students:
        print("No student records found!")
        return

    print("\n===== STUDENT RECORDS =====")

    for student in students:
        print("-------------------------")
        print("Roll Number:", student["Roll Number"])
        print("Name:", student["Name"])
        print("Marks:", student["Marks"])


# Function to search student
def search_student():
    roll = input("Enter Roll Number to search: ")

    students = load_students()

    for student in students:
        if student["Roll Number"] == roll:
            print("\nStudent Found!")
            print("Roll Number:", student["Roll Number"])
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
            return

    print("Student not found!")


# Function to delete student
def delete_student():
    roll = input("Enter Roll Number to delete: ")

    students = load_students()

    updated_students = [
        student for student in students
        if student["Roll Number"] != roll
    ]

    if len(updated_students) == len(students):
        print("Student not found!")
        return

    with open(FILENAME, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["Roll Number", "Name", "Marks"]
        )

        writer.writeheader()
        writer.writerows(updated_students)

    print("Student deleted successfully!")


# Main Menu
while True:

    print("\n==============================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("==============================")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")

    except Exception as e:
        print("An error occurred:", e)
