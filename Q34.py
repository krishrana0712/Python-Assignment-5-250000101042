# Assignment 5, Question 34: Write a program to count the occurrences of a particular word in a text file.

open("demo.txt", "w").write("python is great and python is fast")
with open("demo.txt", "r") as f:
    words = f.read().split()
print("Occurrences of 'python':", words.count("python"))
