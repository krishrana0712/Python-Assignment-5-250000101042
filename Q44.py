# Assignment 5, Question 44: Write a program to delete an existing file using the os module.

import os
open("temp_del.txt", "w").write("Delete me")
os.remove("temp_del.txt")
print("Deleted temp_del.txt")
