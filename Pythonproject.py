 # Student Result System

# Student details
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")

# Marks input
marks = []
total = 0

for i in range(1, 6):
    m = float(input(f"Enter marks of subject {i}: "))
    marks.append(m)
    total += m

# Percentage
percentage = total / 5

# Grade system
if percentage >= 90:
    grade = "A+"
elif percentage >= 75:
    grade = "A"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

# Result Output
print("\n===== STUDENT RESULT =====")
print("Name:", name)
print("Roll No:", roll_no)
print("Marks:", marks)
print("Total Marks:", total)
print("Percentage:", percentage)
print("Grade:", grade)