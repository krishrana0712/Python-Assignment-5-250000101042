# Assignment 5, Question 25: Write a program to demonstrate opening a file in write and read mode (w+).

f = open("demo.txt", "w+")
f.write("Write and Read mode")
f.seek(0)
print(f.read())
f.close()
