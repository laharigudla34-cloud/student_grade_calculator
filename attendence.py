from student_data import students


# 1. Display attendance of all students
def display_attendance():

    if not students:
        print("No student records found!")
        return

    for roll, details in students.items():

        print("\nRoll Number:", roll)
        print("Name:", details["name"])
        print("Attendance:", details["attendance"], "%")


# 2. Find students with low attendance
def low_attendance():

    if not students:
        print("No student records found!")
        return

    found = False

    for roll, details in students.items():

        if details["attendance"] < 75:

            print("\nRoll Number:", roll)
            print("Name:", details["name"])
            print("Attendance:", details["attendance"], "%")

            found = True

    if not found:
        print("All students have sufficient attendance!")


# 3. Calculate average attendance
def average_attendance():

    if not students:
        print("No student records found!")
        return

    total = 0

    for details in students.values():
        total += details["attendance"]

    average = total / len(students)

    print("Class Average Attendance:", round(average, 2), "%")