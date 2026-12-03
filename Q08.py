# Assignment 5, Question 8: Write a program to count the total number of words in a text file.

with open("sample.txt", "w") as f:
    f.write("Python is easy to learn")
with open("sample.txt", "r") as f:
    print("Word count:", len(f.read().split()))
