## Mutable vs Immutable in Python — Deep Dive

# This is one of the most important Python concepts, especially when learning functions, lists, dictionaries, memory management, and interview questions.

# 1. First, understand the basic idea

# Imagine you have a notebook.
# - Mutable: You can erase something and write something new in the same notebook.
# - Immutable: Once written, the original content cannot be changed. If you need different content, you create a new notebook.

# In Python:
# - Mutable objects can be modified after creation.
# - Immutable objects cannot be modified after creation.

name = "Python"
name = "Java"
print(name) #Java
# Important distinction: We didn't modify the original string. We made the variable name refer to another string object.


# Other examples of immutable objects:
# - int
# - float
# - bool
# - str
# - tuple
# - frozenset
# - bytes



# Easy way to remember
# Mutable:
# - list
# - dict
# - set
# Immutable (commonly used):
# - int, float, complex, bool
# - str, tuple, frozenset
# - bytes, range


# Interview question: Is a tuple always immutable?
# Answer: Its structure is immutable, but it can contain mutable objects, such as a list, which can still be modified.