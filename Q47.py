# Assignment 5, Question 47: Write a program to check whether a specified path represents a file or directory.

import os
path = "."
print("Is file:", os.path.isfile(path), "| Is directory:", os.path.isdir(path))
