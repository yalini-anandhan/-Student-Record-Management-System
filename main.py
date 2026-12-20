
import csv
import json
import os

students = []

CSV_FILE = "student.csv"
JSON_FILE = "student.json"


# Add a new student
def add_student():
    print("\n--- Add Student ---")

    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")

    try:
        age = int(input("Enter Age: "))
        cgpa = float(input("Enter CGPA: "))

        if age <= 0 or not 0 <= cgpa <= 10:
            print("Invalid age or CGPA.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    department = input("Enter Department: ")
    email = input("Enter Email: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department,
        "email": email,
        "cgpa": cgpa
    }

    students.append(student)
    print("Student added successfully!")


# Display all students
def view_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\n--------------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Department:", student["department"])
        print("Email:", student["email"])
        print("CGPA:", student["cgpa"])


# Search for a student
def search_student():
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print(student)
            return

    print("Student not found.")


# Update student details
def update_student():
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Department")
            print("4. Update Email")
            print("5. Update CGPA")

            choice = input("Enter your choice: ")

            if choice == "1":
                student["name"] = input("Enter new name: ")

            elif choice == "2":
                try:
                    age = int(input("Enter new age: "))
                    if age <= 0:
                        print("Age must be positive.")
                        return
                    student["age"] = age
                except ValueError:
                    print("Invalid age.")
                    return

            elif choice == "3":
                student["department"] = input("Enter new department: ")

            elif choice == "4":
                student["email"] = input("Enter new email: ")

            elif choice == "5":
                try:
                    cgpa = float(input("Enter new CGPA: "))
                    if not 0 <= cgpa <= 10:
                        print("CGPA must be between 0 and 10.")
                        return
                    student["cgpa"] = cgpa
                except ValueError:
                    print("Invalid CGPA.")
                    return

            else:
                print("Invalid choice.")
                return

            print("Student details updated successfully!")
            return

    print("Student not found.")


# Delete a student
def delete_student():
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# Save records to CSV
def save_to_csv():
    with open(CSV_FILE, "w", newline="") as file:
        fields = ["id", "name", "age", "department", "email", "cgpa"]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)

    print("Records saved to CSV successfully!")


# Save records to JSON
def save_to_json():
    with open(JSON_FILE, "w") as file:
        json.dump(students, file, indent=4)

    print("Records saved to JSON successfully!")


# Load saved records when the program starts
def load_records():
    global students

    if os.path.exists(JSON_FILE):
        try:
            with open(JSON_FILE, "r") as file:
                data = json.load(file)

            if isinstance(data, list):
                students = data
            else:
                print("Invalid JSON data. Starting with empty records.")

        except (json.JSONDecodeError, OSError):
            print("Could not load JSON records.")

    elif os.path.exists(CSV_FILE):
        try:
            with open(CSV_FILE, "r", newline="") as file:
                reader = csv.DictReader(file)
                students = []

                for row in reader:
                    row["age"] = int(row["age"])
                    row["cgpa"] = float(row["cgpa"])
                    students.append(row)

        except (ValueError, OSError):
            print("Could not load CSV records.")


# Main menu
def main():
    load_records()

    while True:
        print("\n================================")
        print("   STUDENT RECORD MANAGEMENT")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Save Records to CSV")
        print("7. Save Records to JSON")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            save_to_csv()

        elif choice == "7":
            save_to_json()

        elif choice == "8":
            print("Thank you for using Student Record Management!")
            break

        else:
            print("Invalid choice. Please try again.")


main()
