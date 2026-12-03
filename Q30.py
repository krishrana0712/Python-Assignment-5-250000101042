# Assignment 5, Question 30: Write a program to demonstrate the use of close() and check whether a file is closed.

open("demo.txt", "w").write("Test")
f = open("demo.txt", "r")
print("Closed before close():", f.closed)
f.close()
print("Closed after close():", f.closed)
