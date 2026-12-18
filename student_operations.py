from student_data import students, SUBJECTS
from export_data import save_students_to_csv
from calculations import (
    calculate_total,
    calculate_average,
    calculate_grade,
    calculate_result,
    find_highest,
    find_lowest
)

def add_student_from_gui(roll, name, marks, attendance):

    # Remove unnecessary spaces
    roll = roll.strip()
    name = name.strip()

    # Validate empty fields
    if not roll or not name:
        return False, "Roll number and name are required!"

    # Check duplicate roll number
    if roll in students:
        return False, "Roll number already exists!"

    # Validate marks
    if len(marks) != len(SUBJECTS):
        return False, "Invalid number of subject marks!"

    if any(mark < 0 or mark > 100 for mark in marks):
        return False, "Marks must be between 0 and 100!"

    # Validate attendance
    if attendance < 0 or attendance > 100:
        return False, "Attendance must be between 0 and 100!"

    # Add student to existing dictionary
    students[roll] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    # Save updated dataset
    save_students_to_csv()

    return True, "Student added successfully!"

# 1. Add a new student
def add_student():

    roll = input("Enter roll number: ")

    if roll in students:
        print("Student already exists!")
        return

    name = input("Enter student name: ")

    marks = []

    for subject in SUBJECTS:
        mark = float(input(f"Enter marks in {subject}: "))
        marks.append(mark)

    attendance = float(input("Enter attendance percentage: "))

    students[roll] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("Student added successfully!")


# 2. Display all students
def display_all_students():

    if not students:
        print("No student records found.")
        return

    for roll, details in students.items():

        print("\nRoll Number:", roll)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("Attendance:", details["attendance"])


# 3. Update student details
def update_student():

    roll = input("Enter roll number to update: ")

    if roll not in students:
        print("Student not found!")
        return

    print("1. Update Name")
    print("2. Update Marks")
    print("3. Update Attendance")

    choice = input("Enter your choice: ")

    if choice == "1":
        students[roll]["name"] = input("Enter new name: ")

    elif choice == "2":
        new_marks = []

        for subject in SUBJECTS:
            mark = float(input(f"Enter new marks in {subject}: "))
            new_marks.append(mark)

        students[roll]["marks"] = new_marks

    elif choice == "3":
        students[roll]["attendance"] = float(
            input("Enter new attendance: ")
        )

    else:
        print("Invalid choice!")
        return

    print("Student details updated successfully!")


# 4. Delete student
def delete_student():

    roll = input("Enter roll number to delete: ")

    if roll in students:
        del students[roll]
        print("Student deleted successfully!")

    else:
        print("Student not found!")
#searchstudents
def search_student():

    roll = input("Enter Student Roll Number: ")

    if roll not in students:
        print("Student not found!")
        return None

    return roll, students[roll]
#individualresults
def display_individual_result():

    student = search_student()

    if student is None:
        return

    roll, details = student

    marks = details["marks"]

    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)
    result = calculate_result(marks)

    print("\n========== INDIVIDUAL STUDENT RESULT ==========")

    print("Roll Number:", roll)
    print("Student Name:", details["name"])

    print("\nSubject-Wise Marks:")

    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i], ":", marks[i])

    print("\nTotal Marks:", total)
    print("Percentage:", round(average, 2), "%")
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)
    print("Highest Marks:", find_highest(marks))
    print("Lowest Marks:", find_lowest(marks))

    print("===============================================")
#update
def update_marks():

    student = search_student()

    if student is None:
        return

    roll, details = student

    print("\nStudent Name:", details["name"])

    print("\nSelect Subject:")

    for i in range(len(SUBJECTS)):
        print(i + 1, ".", SUBJECTS[i])

    try:
        choice = int(input("Enter subject number: "))

        if choice < 1 or choice > len(SUBJECTS):
            print("Invalid subject choice!")
            return

        new_marks = float(input("Enter new marks: "))

        if new_marks < 0 or new_marks > 100:
            print("Marks must be between 0 and 100!")
            return

        old_marks = details["marks"][choice - 1]

        details["marks"][choice - 1] = new_marks

        print("\nMarks Updated Successfully!")
        print("Subject:", SUBJECTS[choice - 1])
        print("Old Marks:", old_marks)
        print("New Marks:", new_marks)

    except ValueError:
        print("Please enter valid numbers!")
