# Assignment 5, Question 28: Write a program to change the file pointer position using seek().

open("demo.txt", "w").write("Python Programming")
with open("demo.txt", "r") as f:
    f.seek(7)
    print("From index 7:", f.read())
