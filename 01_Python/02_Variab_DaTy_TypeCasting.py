## 2. Variables, Data Types and Type Casting

# A. Variables
# A variable is a named reference used to store a value.
# Like suppose the Earth is an memory and you want to create your space in memory but you have to one identification  so the name of the variable is the that identification and the space you created by the help of variable

name = "Enter_Name"
age = 52 # number takes
height = 5.98
is_Student = True
is_Student = False
# is_Student = false > This is wrong because in python there is Capital T and F use for the boolen symbol done

## Note : Python automatically determines the data type. You don't need to declare it explicitly.

#B. Python data types















# | Category | Data type  | Example               |
# | -------- | ---------- | --------------------- |
# | Numeric  | `int`      | `age = 21`            |
# | Numeric  | `float`    | `price = 99.5`        |
# | Numeric  | `complex`  | `x = 2 + 3j`          |
# | Text     | `str`      | `"Python"`            |
# | Boolean  | `bool`     | `True`                |
# | Sequence | `list`     | `[10, 20, 30]`        |
# | Sequence | `tuple`    | `(10, 20, 30)`        |
# | Set      | `set`      | `{10, 20, 30}`        |
# | Mapping  | `dict`     | `{"name": "Kshitij"}` |
# | Null     | `NoneType` | `None`                |

## Important differences:

# - List: Ordered and mutable.
# - Tuple: Ordered and immutable.
# - Set: Unique elements, no guaranteed order.
# - Dictionary: Stores key-value pairs.

#C. Checking data types
# Use the `type()` function.
name = "Student_name"
print(type(name)) # <class 'str'>

x = 2+5j
y = 3+6j
print(type(x)) # <class 'complex'>


#D. Type casting

## Python has two types of type casting (also called type conversion): Implicit and Explicit.
#  Type casting means converting one data type into another.


#String ot integer
x = "100"
y = int(x)
print(y)

#x = "Hello"
#z = int(x)
#print(z)  #ValueError: invalid literal for int() with base 10: 'Hello'

# Integer to float
a = 10
b = float(a)
print(b)        # 10.0
print(type(b))  # <class 'float'>


# Integer, float, Boolen to string
num = 500
value = 10.23
is_Student = True

text1 = str(num)
text2 = str(value)
text3 = str(is_Student)

print(num)
print(value)
print(is_Student)

print(type(text1)) #<class 'str'>
print(type(text2)) #<class 'str'>
print(type(text3)) #<class 'str'>


value1 = 4
value2 = "10"
sum = value1 + value2
print(sum)

#That code raises a TypeError because 
#Python only performs implicit casting between compatible numeric types (like int and float),
#never between numbers and strings.


# 1. Implicit Type Casting (Automatic)
# Python automatically converts one data type into another during operations to prevent data loss—usually converting a smaller numeric type into a larger or more precise one.
# Example: Adding an int and a float automatically converts the result to a float.
#

#(Note: Python will not implicitly convert between unrelated types like int and str—doing "5" + 2 raises a TypeError.)

#2. Explicit Type Casting (Manual)
# You manually convert an object from one data type to another using built-in constructor functions.

# • Common Casting Functions:
# 	• int() — converts to an integer (truncates decimals, e.g., int(3.9) becomes 3, or parses numeric strings like int("10")).
# 	• float() — converts to a floating-point number (e.g., float(5) becomes 5.0).
# 	• str() — converts to a string (e.g., str(100) becomes "100").
# 	• bool() — converts to True or False based on truthiness (0, "", None, [] become False; everything else becomes True).
# 	• list(), tuple(), set() — converts between collection types (e.g., list("abc") becomes ['a', 'b', 'c']).

num_str = "42"
num_int = int(num_str)  # Explicitly cast str to int -> 42

##Other useful conversions:int("25")            # 25
float("25.5")        # 25.5
str(100)             # "100"
list((1, 2, 3))      # [1, 2, 3]
tuple([1, 2, 3])     # (1, 2, 3)
set([1, 1, 2, 3])    # {1, 2, 3}