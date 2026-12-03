# Assignment 5, Question 17: Write a program to copy the contents of one text file into another file.

with open("source.txt", "w") as f:
    f.write("Copy this text.")
with open("source.txt", "r") as src, open("dest.txt", "w") as dst:
    dst.write(src.read())
print("Copied source.txt to dest.txt")
