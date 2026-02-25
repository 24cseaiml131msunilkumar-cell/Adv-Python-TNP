students = {}

def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    students[name] = marks
    print("Student added successfully\n")

def show_all():
    if not students:
        print("No records found\n")
        return

    for name, marks in students.items():
        print(name, "-", marks)

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

def show_report():
    for name, marks in students.items():
        grade = calculate_grade(marks)
        print(f"{name} | Marks: {marks} | Grade: {grade}")

while True:
    print("\n1. Add Student")
    print("2. Show Students")
    print("3. Show Report Card")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_all()
    elif choice == "3":
        show_report()
    elif choice == "4":
        break
    else:
        print("Invalid choice")