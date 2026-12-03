# Assignment 5, Question 49: Write a program to rename a text file and then display its contents.

import os
open("before.txt", "w").write("Content after rename")
if os.path.exists("after.txt"): os.remove("after.txt")
os.rename("before.txt", "after.txt")
with open("after.txt", "r") as f:
    print(f.read())
