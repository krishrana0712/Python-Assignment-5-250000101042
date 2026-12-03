# Assignment 5, Question 39: Write a program to read a file and write its contents into another file in reverse character order.

open("orig.txt", "w").write("Python")
with open("orig.txt", "r") as src, open("rev.txt", "w") as dst:
    dst.write(src.read()[::-1])
print("Reversed content saved to rev.txt")
