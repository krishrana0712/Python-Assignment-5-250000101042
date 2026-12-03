# Assignment 5, Question 29: Write a program to read a file from a specified file pointer position.

open("demo.txt", "w").write("0123456789")
pos = int(input("Enter starting position: "))
with open("demo.txt", "r") as f:
    f.seek(pos)
    print(f.read())
