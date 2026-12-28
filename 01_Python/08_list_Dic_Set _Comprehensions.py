## Topic 7: List, Dictionary and Set Comprehensions

## This topic is important because comprehensions help you write cleaner, shorter and more readable Python code.

## We'll study them individually:
# 1. List comprehension
# 2. Dictionary comprehension
# 3. Set comprehension
# 4. Conditional comprehensions
# 5. Nested comprehensions
# 6. Real-world applications and interview questions

## 1. First, what is comprehension?
## Imagine you have a list of numbers and want to create another list containing their squares.

## Using a normal for loop:

numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num ** 2)

print(squares)   # [1, 4, 9, 16, 25]


#This is correct, but Python gives us a shorter way to achieve the same result.
# Using list comprehension:

numbers = [1, 2, 3, 4, 5]
squares = [num ** 2 for num in numbers]
print(squares)    # [1, 4, 9, 16, 25]


# Note : [1, 4, 9, 16, 25]


#### Definition: Comprehension is a concise way to create a new collection from an existing iterable, optionally applying transformations and conditions.
## Basic syntax : [expression for item in iterable]

numbers = [1, 2, 3, 4, 5, 6]
even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)
# Notice that if comes after the for loop.


## Example 4: If-else inside comprehension
numbers = [1, 2, 3, 4, 5]
result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]
print(result)  # ['Odd', 'Even', 'Odd', 'Even', 'Odd']


# Important difference:
# - if at the end filters elements.
# - if-else before for chooses the output value for each element.




### 3. Dictionary comprehension
# Dictionary comprehension helps create dictionaries dynamically.

# Syntax : {key_expression: value_expression for item in iterable}

numbers = [1, 2, 3, 4]
squares = {x: x ** 2 for x in numbers}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16}

# Here:
# - x becomes the dictionary key.
# - x ** 2 becomes the dictionary value.



## Practical example: Student marks

students = ["Amina", "Rahul", "Priya"]
marks = [75, 90, 85]
result = {
    students[i]: marks[i]
    for i in range(len(students))
}
print(result) # {'Amit': 75, 'Rahul': 90, 'Priya': 85}


# Dictionary comprehension with condition
marks = {
    "Amit": 75,
    "Rahul": 35,
    "Priya": 90,
    "Karan": 28
}

passed = {
    name: score
    for name, score in marks.items()
    if score >= 40
}

print(passed) # {'Amit': 75, 'Priya': 90}

## This is useful when filtering structured data.



### 4. Set comprehension
# Set comprehension creates a set.

# Syntax: {expression for item in iterable}

numbers = [1, 2, 2, 3, 3, 4, 5]
unique_squares = {x ** 2 for x in numbers}
print(unique_squares) # {1, 4, 9, 16, 25}


# Why are duplicates removed?
# Because a set automatically stores unique elements.
# Remember the syntax difference:

# List comprehension
[x for x in numbers]

# Dictionary comprehension
{x: x ** 2 for x in numbers}

# Set comprehension
{x ** 2 for x in numbers}


##5. Nested comprehensions
# Sometimes we work with nested lists.

# Example:

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

## Suppose you want one flat list.

## Using normal loops:
result = []

for row in matrix:
    for num in row:
        result.append(num)

print(result)

### Using nested comprehension:

result = [num for row in matrix for num in row]
print(result)


#### [1, 2, 3, 4, 5, 6, 7, 8, 9]


### Read it in this order:
# 1. for row in matrix
# 2. for num in row
# 3. num gets added to the new list.


### Don't worry if nested comprehensions initially feel difficult. They become easier with practice.



# 6. Where are comprehensions used in real projects?

# Field	                Practical application
# AI/ML	                Transforming feature values
# Data Engineering	    Filtering and transforming records
# GenAI/RAG	            Extracting text or metadata from documents
# Backend	                Preparing API response data
# Data Analysis	        Cleaning and processing collections


# Example: Imagine you receive user records from an API and want only active users

users = [
    {"name": "Amit", "active": True},
    {"name": "Rahul", "active": False},
    {"name": "Priya", "active": True}
]

active_users = [
    user["name"]
    for user in users
    if user["active"]
]

print(active_users) # ['Amit', 'Priya']


# This is a realistic data-processing pattern.

# Professional advice: Comprehensions should improve readability, not reduce it. 
# If the logic becomes complicated or deeply nested, use a normal loop or a named function instead.