# Assignment 5, Question 35: Write a program to search for a specific word in a file and display whether it exists.

open("demo.txt", "w").write("Welcome to Dehradun")
target = "Dehradun"
with open("demo.txt", "r") as f:
    found = target in f.read()
print(f"'{target}' exists:", found)
