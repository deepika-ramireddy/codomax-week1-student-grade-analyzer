
# Student Grade Analyzer
# Codomax Internship - Week 1

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 50:
        return "E"
    else:
        return "F"


def display_report(name, marks):
    total = sum(marks.values())
    average = total / len(marks)

    if any(mark < 35 for mark in marks.values()):
        result = "FAIL"
    else:
        result = "PASS"

    grade = calculate_grade(average)

    print("\n===== STUDENT REPORT =====")
    print("Student Name:", name)

    for subject, mark in marks.items():
        print(subject, ":", mark)

    print("--------------------------")
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)
    print("==========================")


# Get student details
name = input("Enter Student Name: ")

subjects = ["Maths", "Science", "English", "Python", "Social"]

marks = {}

for subject in subjects:
    mark = int(input("Enter " + subject + " marks: "))
    marks[subject] = mark

# Display final report
display_report(name, marks)
