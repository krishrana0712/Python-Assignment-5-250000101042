# Assignment 5, Question 38: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.

open("lower.txt", "w").write("hello python world")
with open("lower.txt", "r") as src, open("upper.txt", "w") as dst:
    dst.write(src.read().upper())
print("Converted to uppercase in upper.txt")
