import csv
from student_data import students, SUBJECTS


# Export student records to CSV
def export_to_csv():

    if not students:
        print("No student records to export!")
        return

    with open("student_records.csv", "w", newline="") as file:

        writer = csv.writer(file)

        # Write column headings
        writer.writerow(
            ["Roll Number", "Name"] + list(SUBJECTS) + ["Attendance"]
        )

        # Write student details
        for roll, details in students.items():

            writer.writerow(
                [roll, details["name"]]
                + details["marks"]
                + [details["attendance"]]
            )

    print("Student records exported successfully!")
    print("File created: student_records.csv")
    
    # Save updated student records
def save_students_to_csv():

    with open("student_records.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Roll Number", "Name"] + list(SUBJECTS) + ["Attendance"]
        )

        for roll, details in students.items():

            writer.writerow(
                [roll, details["name"]]
                + details["marks"]
                + [details["attendance"]]
            )