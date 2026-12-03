# Assignment 5, Question 9: Write a program to display only those lines of a file that contain a particular word.

with open("sample.txt", "w") as f:
    f.write("Python is fun\nJava is verbose\nPython is powerful\n")
word = "Python"
with open("sample.txt", "r") as f:
    for line in f:
        if word in line:
            print(line.strip())
