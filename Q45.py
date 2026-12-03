# Assignment 5, Question 45: Write a program to create a new directory using the os module.

import os
os.makedirs("test_folder", exist_ok=True)
print("Directory 'test_folder' created.")
