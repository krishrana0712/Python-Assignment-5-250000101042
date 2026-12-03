# Assignment 5, Question 23: Write a program to demonstrate opening a file in append mode (a).

f = open("demo.txt", "a")
f.write("\nAppend mode demo")
f.close()
print("Appended in a mode.")
