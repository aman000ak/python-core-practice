# Student Performance Analysis System
# Build a program that analyzes student marks.

# Requirements:
# 1. Ask the user how many students are present.
# 2. Take each student's name.
# 3. Take marks for three subjects.
# 4. Calculate total marks and percentage.
# 5. Assign grades using conditions.
# 6. Store student records in a list of dictionaries.
# 7. Find the topper.
# 8. Calculate the class average.
# 9. Display all student records

students = []

number_of_students = int(input("Enter number of students: "))
for i in range(number_of_students):
    name = input("Enter student name: ")

    marks = []
    for j in range(3):
        mark = float(input(f"Enter subject {j + 1} marks: "))
        marks.append(mark)

    total = sum(marks)
    percentage = total / 3

    if percentage >= 90:
        grade = "A+"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "c"

    else:
        grade = "Needs Improvement"

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
    }

    students.append(student)
print("\n--- All Student Records ---")
for s in students:
    print(
        f"Name: {s['name']}, Marks: {s['marks']}, Total: {s['total']}, Percentage: {round(s['percentage'], 2)}%, Grade: {s['grade']}"
    )

if len(students) > 0:
    # 7. Find the topper
    topper = students[0]
    for s in students:
        if s["total"] > topper["total"]:
            topper = s

    print(
        f"\nTopper: {topper['name']} with {topper['total']} marks ({round(topper['percentage'], 2)}%)"
    )
total_class_percentage = 0
for s in students:
    total_class_percentage += s["percentage"]

class_average = total_class_percentage / len(students)
print(f"Class Average: {round(class_average, 2)}%")
