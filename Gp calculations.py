# Simple GPA Calculator for BS Data Science - Semester 1
def calculate_gpa(marks_list):
    total_points = 0
    for marks in marks_list:
        if marks >= 85:
            total_points += 4.0
        elif marks >= 80:
            total_points += 3.7
        elif marks >= 75:
            total_points += 3.3
        elif marks >= 70:
            total_points += 3.0
        else:
            total_points += 2.5
    return round(total_points / len(marks_list), 2)

semester_marks = [88, 82, 79, 91, 85]
print("Estimated Semester GPA:", calculate_gpa(semester_marks))
