# Assignment 5, Question 13: Write a program to write multiple lines into a file using the writelines() function.

lines = ["First line\n", "Second line\n", "Third line\n"]
with open("multi.txt", "w") as f:
    f.writelines(lines)
print("Lines written using writelines().")
