# Assignment 5, Question 14: Write a program to accept text from the user and store it in a file.

text = input("Enter text to save: ")
with open("user_input.txt", "w") as f:
    f.write(text)
print("Saved to user_input.txt")
