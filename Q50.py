# Assignment 5, Question 50: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.

import os
filename = "lifecycle.txt"
f = open(filename, "w")
f.write("Temporary lifecycle data")
f.close()

f = open(filename, "r")
print("Read content:", f.read())
f.close()

os.remove(filename)
print(f"{filename} deleted successfully.")
