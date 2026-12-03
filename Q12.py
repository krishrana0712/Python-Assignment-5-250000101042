# Assignment 5, Question 12: Write a program to write five student names into a text file.

names = ["Aarav\n", "Ananya\n", "Rohan\n", "Sneha\n", "Vikram\n"]
with open("students.txt", "w") as f:
    f.writelines(names)
print("Five student names written.")
