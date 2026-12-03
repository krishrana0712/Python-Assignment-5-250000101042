# Assignment 5, Question 10: Write a program to display the contents of a file in reverse order of lines.

with open("sample.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\n")
with open("sample.txt", "r") as f:
    for line in reversed(f.readlines()):
        print(line.strip())
