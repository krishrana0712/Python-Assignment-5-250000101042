# Assignment 5, Question 27: Write a program to display the current file pointer position using tell().

open("demo.txt", "w").write("ABCDEF")
with open("demo.txt", "r") as f:
    print("Initial pos:", f.tell())
    f.read(3)
    print("After reading 3 chars:", f.tell())
