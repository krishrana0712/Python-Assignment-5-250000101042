# Assignment 5, Question 1: Write a Python program to open an existing text file in read mode and display its contents.

with open("sample.txt", "w") as f:
    f.write("Hello File Handling!\n")
with open("sample.txt", "r") as f:
    print(f.read())
