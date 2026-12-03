# Assignment 5, Question 19: Write a program to store the multiplication table of a given number in a text file.

n = int(input("Enter number: "))
with open("table.txt", "w") as f:
    for i in range(1, 11):
        f.write(f"{n} x {i} = {n * i}\n")
print("Multiplication table saved to table.txt")
