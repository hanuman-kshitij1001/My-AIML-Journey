### 3. Python Input/Output, Comments and Docstrings

# We'll cover three things:

# 1. input() and print()  # Input/Output
# 2. Comments (#)
# 3. Docstrings (""" """)


# A. Input and Output
# Output — print()

##Used to display information.

name = "Kshitij"
age = 22

print(name)
print(age)
print("Hello Python")

#You can also control formatting:
name = "Kshitij"
age = 21

print("My name is", name, "and my age is", age)
print(f"My name is {name} and my age is {age}")


# More practice on formating

Value1 = "Enter name"
Value2 ="Please ignore"
Value3 = 85622
Value4 = "😊"

print("Please display your name When you have to" , Value1, "And If You Dont like to print your name -", Value2, "Now Your Score is :" , Value3, Value4)
print(f"Please {Value1} Already enter {Value2} You Score is {Value3} {Value4}")

#The second approach uses an f-string, which is very useful in Python.

# Input — input()  # Used to accept information from the user.

name = input("Please Enter your Input Don't Warry about that python will detect automatically your data type ")
print(f"WellCome back {name}")
print(type(name))



# line change karne ke liye "\n"
name = input("Please Enter your Input Don't Warry about that python will detect automatically your data type \n")
print(f"WellCome back {name}")
print(type(name))  # You Enter Integer but the type was print as <class 'str'>
## Note:Important: input() always returns a string (str), even when the user enters a number.

#If you need an integer:
#agr tume Data type batna hai ki kon sa Chiaye to Typecast kar do
name = int(input("Please Enter your Input Don't Warry about that python will detect automatically your data type \n"))
print(f"WellCome back {name}") 

print(type(name)) #<class 'int'>




# B. Comments
# Comments explain code. Python ignores them during execution.

# Single-line comment:

# Calculate the student's age
age = 21

#Inline comment:

age = 21  # Student's age

# Diffrence Samjh me aya kya? 


#1. Single-Line Comment (Alag Line Mein likha jata hai)
#2. Inline Comment (Code Wali Line Mein Likha jata hai )
#Note: Dono ke liye same symbol (# Python mein)


#C. Docstrings
#A docstring describes the purpose of a module, class, or function.



#- Docstrings are an important part of writing professional, readable, and maintainable Python code.
#  When you work on AI/ML projects, APIs, libraries, or large codebases, you'll frequently encounter them.


#1. What exactly is a docstring?
# A docstring (documentation string) is a string used to explain the purpose of a Python module, class, or function.
# Imagine you create a function called calculate_average().
# Now 
# Another developer opens your code. They might ask:
# - What does this function do?
# - What inputs does it accept?
# - What does it return?
# - What errors can it raise?
# A docstring answers these questions.
#The text inside the triple quotes is the docstring.
def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.

    Args:
        numbers: A list of numerical values.

    Returns:
        The average of the numbers.
    """
    return sum(numbers) / len(numbers)


#2. How do we write docstrings?
#Python supports different string delimiters, but the conventional style for docstrings is triple double quotes (""" """).

def greet():
    """Display a welcome message.""" 
    print("Welcome to Python!")


# You can also write a multiline docstring:
def greet_user(name):
    """
    Greet a user by their name.

    This function displays a personalized
    welcome message.
    """
    print(f"Welcome, {name}!")

#Important rule: A docstring must be the first statement inside the function, class, or module to be recognized as its docstring.

# This is a docstring:
def add(a, b):
    """Add two numbers."""
    return a + b


# This is not recognized as a docstring:
def add(a, b):
    # Add two numbers
    """This is just a regular string here."""
    return a + b


# 3. Docstrings vs Comments

# This is a common interview question.
# Look at both examples:

# Example A: Comment
# This function adds two numbers
def add(a, b):
    return a + b

# Example B: Docstring
def add(a, b):
    """Add two numbers and return the result."""
    return a + b

# Haan, Python docstring ko read karta hai aur use memory mein store bh
# jabki normal comments (#) ko Python poori tarah ignore kar deta hai.

#Jab Python aapka code run (compile) karta hai, toh woh comments ko hata deta hai, lekin docstring ko function, class, ya module ke saath ek special attribute (__doc__) mein save kar leta hai.
# Python stores the docstring in the function's __doc__ attribute.
# You can also access the built-in help() function:

# Difference:
# - .__doc__ retrieves the documentation string.
# - help() provides a formatted documentation view.

###Kaise Pata Chalta Hai Ki Python Docstring Read Karta Hai?
# Aap runtime (program chalte waqt) par docstring ko access kar sakte hain:

def greet():
    """ this is Our Function Which is Welcoming our user..."""
    print("Hello user paisa do")
#Output: Help on function greet in module __main__:  

print(greet.__doc__)
#output:
# greet()
#     this is Our Function Which is Welcoming our user...


# 2- help() function se:
help(greet)
# Output mein function ke naam ke saath uski docstring bhi dikhayega



# Ek Chhota Sa Exception (-OO Flag)

# Agar aap terminal se Python ko optimize mode (python -OO script.py) mein run karte hain,
# tabhi Python memory bachane ke liye docstrings ko bytecode se hatata hai. Normal mode mein 
# woh hamesha read aur store hoti hain.



# 5. Anatomy of a professional docstring
# Let's take a practical example.


def calculate_discount(price, discount):
    """
    Calculate the discounted price.

    Args:
        price (float): Original product price.
        discount (float): Discount percentage (0–100).

    Returns:
        float: Final price after discount.

    Raises:
        ValueError: If price is negative or discount
                    is outside the range 0–100.
    """
    if price < 0 or not 0 <= discount <= 100:
        raise ValueError("Invalid price or discount")

    return price - (price * discount / 100)



















# Let's understand its structure:

# | Section           | Meaning                     |
# | ----------------- | --------------------------- |
# | Short description | What does the function do?  |
# | `Args`            | What inputs does it accept? |
# | `Returns`         | What does it return?        |
# | `Raises`          | What errors can occur?      |

# These sections make code easier to understand and maintain.

## **6. Different docstring conventions**

# Python developers commonly use three documentation styles.

### **A. Google Style**
def add(a, b):
    """
    Add two numbers.
    Args:
        a (int): First number.
        b (int): Second number.

    Returns:
        int: Sum of the numbers.
    """
    return a + b

### **B. NumPy Style**
def add(a, b):
    """
    Add two numbers.
    Parameters
    ----------
    a : int
        First number.
    b : int
        Second number.

    Returns
    -------
    int
        Sum of the numbers.
    """
    return a + b


### **C. Sphinx / reStructuredText Style**
def add(a, b):
    """
    Add two numbers.

    :param a: First number.
    :param b: Second number.
    :return: Sum of the numbers.
    """
    return a + b

# **Which one should you learn?**
# I'd recommend starting with Google Style. It is readable and widely used in Python projects.



# 10. What you should remember
# 1. Docstrings document modules, classes, and functions.
# 2. Use triple double quotes (""" """).
# 3. A docstring must be the first statement in its scope.
# 4. Access it using .__doc__.
# 5. Use help() to view formatted documentation.
# 6. Google, NumPy, and Sphinx are common documentation styles.