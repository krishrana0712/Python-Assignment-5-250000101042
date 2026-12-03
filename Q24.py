# Assignment 5, Question 24: Write a program to demonstrate opening a file in read and write mode (r+).

open("demo.txt", "w").write("Hello World")
f = open("demo.txt", "r+")
print("Before:", f.read())
f.seek(0)
f.write("Hi   ")
f.close()
