# Assignment 5, Question 40: Write a program to merge the contents of two text files into a third file.

open("f1.txt", "w").write("Part 1\n")
open("f2.txt", "w").write("Part 2\n")
with open("f1.txt") as f1, open("f2.txt") as f2, open("merged.txt", "w") as out:
    out.write(f1.read() + f2.read())
print("Merged into merged.txt")
