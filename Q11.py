# Assignment 5, Question 11: Write a program to create a new text file and write a welcome message into it.

with open("welcome.txt", "w") as f:
    f.write("Welcome to Python File Handling!")
print("welcome.txt created successfully.")
