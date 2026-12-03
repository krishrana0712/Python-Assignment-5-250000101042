# Assignment 5, Question 21: Write a program to demonstrate opening a file in read mode (r).

open("demo.txt", "w").write("Read mode demo")
f = open("demo.txt", "r")
print(f.read())
f.close()
