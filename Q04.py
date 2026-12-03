# Assignment 5, Question 4: Write a program to read a file line by line using the readline() function.

with open("sample.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\n")
with open("sample.txt", "r") as f:
    line = f.readline()
    while line:
        print(line.strip())
        line = f.readline()
