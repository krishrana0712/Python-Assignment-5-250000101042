# Assignment 5, Question 33: Write a program to count the number of digits and special characters in a text file.

open("demo.txt", "w").write("Roll#101!")
with open("demo.txt", "r") as f:
    text = f.read()
digits = sum(c.isdigit() for c in text)
special = sum(not c.isalnum() and not c.isspace() for c in text)
print("Digits:", digits, "Special:", special)
