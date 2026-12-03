# Assignment 5, Question 20: Write a program to store the first 100 natural numbers in a text file.

with open("numbers_1_to_100.txt", "w") as f:
    for i in range(1, 101):
        f.write(f"{i}\n")
print("Numbers 1 to 100 saved.")
