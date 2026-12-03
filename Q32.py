# Assignment 5, Question 32: Write a program to count the number of uppercase and lowercase letters in a file.

open("demo.txt", "w").write("PyThOn 101")
with open("demo.txt", "r") as f:
    text = f.read()
print("Upper:", sum(c.isupper() for c in text), "Lower:", sum(c.islower() for c in text))
