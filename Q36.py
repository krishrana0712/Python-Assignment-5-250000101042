# Assignment 5, Question 36: Write a program to find the longest word in a text file.

open("demo.txt", "w").write("Python programming language")
with open("demo.txt", "r") as f:
    words = f.read().split()
print("Longest word:", max(words, key=len))
