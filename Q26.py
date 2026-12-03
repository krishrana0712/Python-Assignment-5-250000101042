# Assignment 5, Question 26: Write a program to demonstrate opening a file in append and read mode (a+).

f = open("demo.txt", "a+")
f.write("\nAppended line")
f.seek(0)
print(f.read())
f.close()
