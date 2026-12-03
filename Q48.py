# Assignment 5, Question 48: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().

import os
open("check.txt", "w").write("12345")
print("Exists:", os.path.exists("check.txt"))
print("Size:", os.path.getsize("check.txt"), "bytes")
