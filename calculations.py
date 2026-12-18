def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else:
        return "F"


def calculate_result(marks):

    for mark in marks:

        if mark < 40:
            return "FAIL"

    return "PASS"


def find_highest(marks):
    return max(marks)


def find_lowest(marks):
    return min(marks)