# Assignment 5, Question 16: Write a program to demonstrate the difference between write mode and append mode.

with open("mode_demo.txt", "w") as f:
    f.write("Written with w mode\n")
with open("mode_demo.txt", "a") as f:
    f.write("Appended with a mode\n")
with open("mode_demo.txt", "r") as f:
    print(f.read())
