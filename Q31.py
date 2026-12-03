# Assignment 5, Question 31: Write a program to count the number of vowels in a text file.

open("demo.txt", "w").write("Education is power")
with open("demo.txt", "r") as f:
    text = f.read()
print("Vowels:", sum(1 for c in text.lower() if c in "aeiou"))
