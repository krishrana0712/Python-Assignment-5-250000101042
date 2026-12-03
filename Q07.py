# Assignment 5, Question 7: Write a program to count the total number of lines in a text file.

with open("sample.txt", "w") as f:
    f.write("A\nB\nC\n")
with open("sample.txt", "r") as f:
    print("Line count:", len(f.readlines()))
