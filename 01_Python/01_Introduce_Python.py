# 1. Python syntax, indentation and PEP 8

# A. Python syntax
# Syntax means the rules for writing valid Python code.

name = "Kshitij Tiwari btech CSE Student - Wants A job thats why we are Build Skills"
Age = 20356
print(name)
print(Age)


# Note: Python executes instructions line by line.

# B. Indentation
# Indentation means the spaces at the beginning of a line. Python uses indentation to identify code blocks.

age = 20
if age > 5:
    print("I am Able to run this If Block")
    if age > 9:
        print("I am again Able to print this block if age is greater then 9")
        if age > 19:
            print("Eligible")
print("This code is Writen after if block")


# Notice:
# - The Three print() statements inside if have four spaces.
# - The last print() is outside the if block.

# Note: Incorrect indentation can cause an IndentationError.

#C. code style(PEP 8)
# PEP 8 is Python's official style guide. It helps developers write readable and consistent code.

##Remember: PEP 8 is primarily about code style, not a requirement for code execution.

# Quick practice — Topic 1

# What will this code print?
x = 10

if x > 5:
    print("A")
    if x > 8:
        print("B")

print("C")

# Output: A B C