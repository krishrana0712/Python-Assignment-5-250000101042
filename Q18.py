# Assignment 5, Question 18: Write a program to write student details such as name, roll number and marks into a file.

with open("student_details.txt", "w") as f:
    f.write("Name: Aarav\nRoll No: 101\nMarks: 94\n")
print("Student details written.")
