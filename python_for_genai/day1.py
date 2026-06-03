name = input("Enter your name: ")
age = int(input("Enter age: "))
height = float(input("Enter your height: "))
fav = input("Enter fav programming language: ")
exp = int("Enter years of experience: ")
is_python = input("Learning python (yes/no)")

# using f-string for clean output
result = f"""
=== Personal Information ===
Name: {name}
Age: { age}
Height: {height}
Programming: {fav}
Experience: {exp}
learning_python: {is_python}
==============
"""

print(result)