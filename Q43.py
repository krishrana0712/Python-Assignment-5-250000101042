# Assignment 5, Question 43: Write a program to rename an existing file using the os module.

import os
open("old_name.txt", "w").write("Rename test")
if os.path.exists("new_name.txt"): os.remove("new_name.txt")
os.rename("old_name.txt", "new_name.txt")
print("Renamed old_name.txt to new_name.txt")
