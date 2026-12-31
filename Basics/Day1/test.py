# a = 10
# b = 20
# total = a + b
# print(total)
# # TEsted Formatter


# Swap two variables without using a third variable.
# a = int(input("Enter the value of a : "))
# b = int(input("Enter the value of b : "))
# a, b = b, a
# print(a, b)

# Write a program to calculate simple interest.
# P = int(input("Enter the value of total amount : "))
# r = int(input("Enter the value of rate : "))
# t = int(input("Enter the value of time : "))
# si = (P * r * t) / 100
# print(f"the value of simple intrest : {float(si)}")

# Create a dictionary representing an employee with name, ID, salary and skills.?
# employee = {
#     "name": "Aman kumar",
#     "age": "45",
#     "ID": "AK00017",
#     "skills": ["python", "AI", "Research", "Rich"],
#     "salary": "4500000",
# }
# print(employee)

# for key, value in employee.items():
#     print(f"{key}: {value}")


# Create a list of five programming languages and print its length.

# skills = ["python", "AI", "Research", "Rich", "buissness"]
# print(len(skills))
# print(", ".join(skills))
# for skill in skills:
#     print(skill)
# print(skills)

# numbers = [1, 2, 3, 4, 5]

# squares = []

# for n in numbers:
#     squares.append(n * n)

# print(squares)
# numbers = [1, 2, 3, 4, 5]

# squares = [n * n for n in numbers]

# print(squares)

# Program 1: Remove duplicate values
# numbers = [10, 20, 10, 30, 20, 40, 50]

# unique_numbers = list(set(numbers))

# print(unique_numbers)

# Program 2: Count words in a sentence
# sentence = "Python is easy and Python is powerful"

# words = sentence.lower().split()

# word_count = {}

# for word in words:
#     word_count[word] = word_count.get(word, 0) + 1

# print(word_count)


# Program 3: Student marks analysis
# students = {"Aman": 85, "Rahul": 90, "Priya": 78, "Neha": 95}

# average = sum(students.values()) / len(students)

# topper = max(students, key=students.get)

# print("Average:", average)
# print("Topper:", topper)
# print("Topper Marks:", students[topper])


# Program 4: Extract information from AI-style JSON data
# response = {
#     "status": "success",
#     "data": {
#         "question": "What is Python?",
#         "answer": "Python is a programming language.",
#         "confidence": 0.95,
#     },
# }

# print(response["data"]["question"])
# print(response["data"]["answer"])
# print(response["data"]["confidence"])
