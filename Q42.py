# Assignment 5, Question 42: Write a program to display the name and other available information of a file using appropriate file-related functions.

import os
open("info.txt", "w").write("File info test")
with open("info.txt", "r") as f:
    print("Name:", f.name, "| Mode:", f.mode, "| Closed:", f.closed)
print("Size (bytes):", os.path.getsize("info.txt"))
