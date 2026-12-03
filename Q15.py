# Assignment 5, Question 15: Write a program to append additional text to an existing file.

with open("sample.txt", "w") as f:
    f.write("Initial content.\n")
with open("sample.txt", "a") as f:
    f.write("Appended content.\n")
with open("sample.txt", "r") as f:
    print(f.read())
