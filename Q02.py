# Assignment 5, Question 2: Write a program to read the entire contents of a file using the read() function.

with open("sample.txt", "w") as f:
    f.write("Reading entire file with read().\n")
with open("sample.txt", "r") as f:
    content = f.read()
    print(content)
