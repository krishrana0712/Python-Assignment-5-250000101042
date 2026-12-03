# Assignment 5, Question 5: Write a program to read all lines of a file using the readlines() function.

with open("sample.txt", "w") as f:
    f.write("First\nSecond\nThird\n")
with open("sample.txt", "r") as f:
    lines = f.readlines()
    print(lines)
