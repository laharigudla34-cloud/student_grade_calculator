from student_data import students, SUBJECTS
from calculations import calculate_average , calculate_grade , calculate_result



# 1. Calculate class average
def class_average():

    if not students:
        print("No student records found!")
        return

    total = 0

    for details in students.values():
        total += sum(details["marks"]) / len(SUBJECTS)

    average = total / len(students)

    print("Class Average:", round(average, 2))


# 2. Find topper
def find_topper():

    if not students:
        print("No student records found!")
        return

    topper = None
    highest_average = -1

    for roll, details in students.items():

        average = sum(details["marks"]) / len(SUBJECTS)

        if average > highest_average:
            highest_average = average
            topper = (roll, details["name"])

    print("Class Topper:", topper[1])
    print("Roll Number:", topper[0])
    print("Average Marks:", round(highest_average, 2))


# 3. Find subject-wise average
def subject_wise_average():

    if not students:
        print("No student records found!")
        return

    for i, subject in enumerate(SUBJECTS):

        total = 0

        for details in students.values():
            total += details["marks"][i]

        average = total / len(students)

        print(subject, "Average:", round(average, 2))
#class performance
def class_performance():

    if not students:
        print("No student records available!")
        return

    total_students = len(students)

    total_average = 0
    pass_count = 0
    fail_count = 0

    print("\n========== CLASS PERFORMANCE ==========")

    for roll, details in students.items():

        marks = details["marks"]

        average = calculate_average(marks)

        total_average += average

        result = calculate_result(marks)

        if result == "PASS":
            pass_count += 1
        else:
            fail_count += 1

    class_average = total_average / total_students

    print("Total Students:", total_students)
    print("Class Average:", round(class_average, 2))
    print("Passed Students:", pass_count)
    print("Failed Students:", fail_count)

    print("\nSubject-Wise Class Average:")

    for i in range(len(SUBJECTS)):

        subject_total = 0

        for details in students.values():
            subject_total += details["marks"][i]

        subject_average = subject_total / total_students

        print(SUBJECTS[i], ":", round(subject_average, 2))

    print("=======================================")
#student ranking
def student_ranking():

    if not students:
        print("No student records available!")
        return

    ranking = []

    for roll, details in students.items():

        marks = details["marks"]

        average = calculate_average(marks)

        grade = calculate_grade(average)

        ranking.append((roll, details["name"], average, grade))

    ranking.sort(key=lambda x: x[2], reverse=True)

    print("\n========== STUDENT RANKING ==========")

    print("Rank\tRoll No\tName\t\tAverage\tGrade")

    for i, student in enumerate(ranking, start=1):

        roll, name, average, grade = student

        print(i, "\t", roll, "\t", name, "\t",
              round(average, 2), "\t", grade)

    print("====================================")