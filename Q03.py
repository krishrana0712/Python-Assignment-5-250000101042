# Assignment 5, Question 3: Write a program to read only the first 10 characters from a file.

with open("sample.txt", "w") as f:
    f.write("Python Programming Assignment")
with open("sample.txt", "r") as f:
    print("First 10 chars:", f.read(10))
