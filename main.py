# Student Grade Calculator
# Main Program

from student_operations import *
from class_analysis import *
from calculations import *
from attendence import *
from export_data import *
from student_data import *


def display_menu():
    print("\n========== STUDENT GRADE CALCULATOR ==========")
    print("1. Add Student")
    print("2. Display Individual Result")
    print("3. Display All Students")
    print("4. Class Performance Analysis")
    print("5. Find Class Topper")
    print("6. Delete Student")
    print("7. Update Student Marks")
    print("8. Student Ranking")
    print("9. Exit")
    print("===============================================")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-9): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_individual_result()

        elif choice == "3":
            display_all_students()

        elif choice == "4":
            class_performance()

        elif choice == "5":
            find_topper()

        elif choice ==  "6":
            delete_student()

        elif choice == "7":
            update_marks()

        elif choice == "8":
            student_ranking()

        elif choice == "9":
            print("Thank you for using Student Grade Calculator!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()