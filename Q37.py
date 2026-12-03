# Assignment 5, Question 37: Write a program to read a file and display only those lines that start with a particular character.

open("demo.txt", "w").write("Apple\nBanana\nApricot\nCherry\n")
with open("demo.txt", "r") as f:
    for line in f:
        if line.startswith("A"):
            print(line.strip())
