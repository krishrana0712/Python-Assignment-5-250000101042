# Assignment 5, Question 6: Write a program to count the total number of characters in a text file.

with open("sample.txt", "w") as f:
    f.write("Hello World")
with open("sample.txt", "r") as f:
    print("Character count:", len(f.read()))
