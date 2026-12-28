## Python Lambda Functions — Deep Dive

#1. First, understand the problem lambda solves
#- Imagine you need to calculate the square of a number.

#You already know how to write a normal function:
def Square(nums):
    return nums*nums
value = int(input())
print(Square(value))

# This works perfectly.
# But suppose you need a very small function that performs just one simple operation, and you don't want to write a full def block.
# Python provides lambda functions for this purpose.

# 2. What is a lambda function?
#    A lambda function is a small, anonymous function that can accept multiple arguments but contains only one expression.

## Let's understand three important words:
# - Anonymous: A function created without a conventional def-based name.
# - Arguments: Values passed into the function.
# - Expression: Code that produces a value.

# Syntax
# lambda arguments: expression
lambda x:x*x

# Part	        Meaning
# lambda	        Keyword used to create a lambda function
# x	            Input parameter
# :	            Separates parameters from expression
# x * x	        Expression whose result is returned


## 3. How do we execute a lambda function?
#     Look at this code:

square = lambda x: x * x

print(square(5))
print(square(8))


# Let's understand what happened.
# 1. lambda x: x * x creates a function.
# 2. We assign that function to the variable square.
# 3. square(5) calls the function with x = 5.
# 4. The expression x * x evaluates to 25.
# 5. Python automatically returns the expression's result.

#### Important: Lambda functions do not require an explicit return statement.


### Compare:

# Normal function
def square(x):
    return x * x

# Lambda function
square = lambda x: x * x


##### Note: Both perform the same operation.


## **4. Lambda vs Normal Function (**`def`**)**

# This is one of the most important interview questions.

# | Feature       | Normal function                  | Lambda function                  |
# | ------------- | -------------------------------- | -------------------------------- |
# | Keyword       | `def`                            | `lambda`                         |
# | Name          | Usually named                    | Anonymous by design              |
# | Body          | Multiple statements possible     | One expression                   |
# | Return        | Explicit `return` generally used | Automatically returns expression |
# | Documentation | Supports docstrings              | No function-body docstring       |
# | Best for      | Complex/reusable logic           | Small, simple operations         |


### When should you use which?

# Use def when:
# - Logic is complex.
# - You need multiple statements.
# - You want a meaningful function name and docstring.
# - You expect the function to be reused.


# Use lambda when:
# - The operation is small.
# - You need a function temporarily.
# - You are passing a simple function to another function.


#### 5. Lambda with different numbers of arguments


## A lambda can accept zero, one, two, or multiple arguments.


# A. Zero arguments
message = lambda: "Hello Python"
print(message())


## B. One argument
square = lambda x: x ** 2
print(square(6))

### C. Two arguments
add = lambda a, b: a + b
print(add(10, 20))


## D. Three arguments
calculate = lambda a, b, c: a + b + c
print(calculate(10, 20, 30))

## Remember: Multiple arguments are allowed, but the lambda body must still be a single expression.


## 6. Can lambda use conditions?
## Yes! This is very important.
## You can use Python's conditional expression (ternary operator) inside a lambda.
# Syntax
#lambda arguments: value_if_true if condition else value_if_false

# Example:

check = lambda x: "Even" if x%2 == 0 else "Odd"
print(check(10))
print(check(17))

#7. Lambda with built-in functions — the most useful part
## Now we reach the practical applications.
## In real-world Python development, lambda functions are often passed as arguments to other functions.

## Let's study three particularly useful functions.

## A. Lambda with map()
# Purpose: Transform every item in an iterable.
# Syntax: map(function, iterable)

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print(squares)


# Notice:
# - map() applies the function to each element.
# - map() returns an iterator.
# - list() converts that iterator into a list.


# B. Lambda with filter()
## Purpose: Select only those elements that satisfy a condition.
# Syntax: filter(function, iterable)

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# Remember the difference:
# - map() → transforms elements.
# - filter() → selects elements.


#### Aur Bhi Ess ebahut sari jagha hai jaha pe Lamda use karte ho tum




# 10. Important interview questions

# These are the concepts I would prioritize:
# 1. What is a lambda function in Python?
# 2. What is the difference between lambda and def?
# 3. Can a lambda function accept multiple arguments?
# 4. Can a lambda function contain multiple statements?
# 5. Does a lambda function need an explicit return?
# 6. What is the difference between map() and filter()?
# 7. How can lambda be used with sorted()?
# 8. What is reduce() and where is it defined?