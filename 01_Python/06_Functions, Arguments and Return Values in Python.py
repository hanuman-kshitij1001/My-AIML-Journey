## Functions, Arguments and Return Values in Python
# Very important for AI/ML and interviews
## Functions are one of the most important concepts in Python. Almost every professional Python project uses them.







# General Function Types

# 1. Built-in Functions (e.g., print(), len(), type())
# 2. User-Defined Functions (def keyword se banne wale)
# 3. Lambda Functions (Anonymous / one-line functions)
# 4. Recursive Functions (Jo khud ko call karte hain)

# Types of User-Defined Functions (Input/Output ke Basis Par)

# 1. No Arguments, No Return Value
# 2. With Arguments, No Return Value
# 3. No Arguments, With Return Value
# 4. With Arguments, With Return Value

# Types of Function Arguments (Parameters ke Basis Par)

# 1. Positional Arguments
# 2. Default Arguments
# 3. Keyword Arguments
# 4. Arbitrary / Variable-Length Arguments (*args aur **kwargs)
# Kya aap inmein se kisi specific list (jaise Function Arguments ke types) ke examples dekhna chahenge?






# We'll cover:
# 1. What are functions and why do we need them?
# 2. Function definition and calling.
# 3. Parameters vs arguments.
# 4. Types of arguments.
# 5. Return values.
# 6. Local and global variables.
# 7. *args and **kwargs.
# 8. Recursion and practical industry usage.

# A. What is a function?
# A function is a reusable block of code designed to perform a particular task.
# Imagine you have to calculate the sum of two numbers 100 times.

# Without functions:
a = 10
b = 20
print(a + b)

a = 50
b = 30
print(a + b)

a = 100
b = 200
print(a + b)
# This creates unnecessary repetition.

# With a function:

def calculate_sum(a, b):
    print(a + b)

calculate_sum(10, 20)
calculate_sum(50, 30)
calculate_sum(100, 200)

# Note: Now we have written the logic once and reused it multiple times.

#B: B. Function syntax:

# def function_name(parameters):
#     # Function ka code (4 spaces indentation ke saath)
#     return result  # Optional


# - def: Keyword used to define a function.
# - function_name: Name of the function.
# - parameters: Input variables.
# - return: Sends a result back to the caller.

# Types of User-Defined Functions (Input/Output ke Basis Par)

# 1. No Arguments, No Return Value
# 2. With Arguments, No Return Value
# 3. No Arguments, With Return Value
# 4. With Arguments, With Return Value


# C. Parameters vs Arguments = This is a common interview question.

def greet(name):       # name is a parameter
    print("Hello", name)

greet("Kshitij")       # "Kshitij" is an argument

# Parameter	                                                 Argument
# Variable in function definition	                         Actual value passed during function call
# name	                                                     """Kshitij"""



## D. Types of arguments in Python
# Python supports several ways to pass arguments.

####1. Positional arguments = Values are assigned according to their position.

def student(name, age):
    print(name, age)  # Agr mai esse ess tarha use karunga toh ye ek line me ayenge
    print(name, "\n", age , ) # Esse mai enge Alag line me print kar sakta hun
    print(f"My name Is {name} and My age is {age}")

student("Kshitj Tiwari", 23)

# Yaha postionalargument ka kya matlb hua 
# Here, "Kshitij" goes to name, and 21 goes to age.
# Bass etna he matlb hai 

## agr tumhe ess likha hai  student(23,"Kshitj Tiwari")
# yaha pe ek cheez yad rakha na hai ki jo waha pe paheel create hai usme yaha se pheli value hi jayege aur agr tumne uska type string rakha hai au yaha integer de rahe ho toh waha pe ye wali value jayege
# Basically 
# Python mein "First come, first served" (position) chalta hai—pehli value pehle parameter mein hi jayegi, chahe uska data type kuch bhi ho.

# Example Se Samjhein Ki Wahan Kya Hoga:
def student(name, age):
    # Maan lijiye aapne name ko string samajh kar .upper() lagaya
    # aur age ko integer samajh kar + 1 kiya:
    print(name.upper(), age + 1)

# Agar aapne palat kar bheja:
student(21, "Kshitij")


# Kya hoga?

# 1. name mein 21 chala gaya aur age mein "Kshitij" chala gaya.
# 2. Jaise hi Python name.upper() chalayega, woh crash ho jayega aur bolega:
# AttributeError: 'int' object has no attribute 'upper' (kyunki integer ko uppercase nahi kar sakte).
# 3. Agar sirf print(name, age) likha hota, toh error nahi aata kyunki print() har type ko print kar deta hai—lekin galat data print hota.

# Python: Gate se andar aane deta hai, lekin andar jab us value par koi operation hota hai tab error deta hai (Runtime error).


# Isse Bachne Ke 2 Tarike:

# 1. Keyword Arguments use karein: student(age=21, name="Kshitij")—isse order ki tension khatam ho jaati hai.

# 2. Type Hints (str, int) lagayein: Code likhte waqt hi VS Code/PyCharm aapko red line dikha kar alert kar dega:
def student(name: str, age: int):
    print(name.upper(), age + 1)



##### 2. Keyword arguments = You explicitly specify the parameter name.
def student(name, age):
    print(name, age)

student(age=21, name="Kshitij")
# Output : Kshitij 21 
# Notice that the order doesn't matter because we specified the names.

##### 3. Default arguments == A parameter can have a default value.
# Haam Paheel Se hi parameter me uski value pass kar dete hai

def greet(name, message="Welcome"):
    print(message, name)

greet("Kshitij")
greet("Rahul", "Good morning")

# Output:
# Welcome Kshitij
# Good morning Rahul

# If you don't provide message, Python uses "Welcome".

##### Ek bahut hee Common Sa Question hota hai agr mai parameter me default value de raha hun aur argument me bhi value de raha hun(Matlb function call karte waqt bhi vakue de diya hun) toh Ki value Excute hoti hai

# Agar aapne default parameter rakha hai aur function call karte waqt argument mein bhi uski value pass kar di hai, toh aapki pass ki hui nayi value (argument) hi execute hogi—default value override (ignore) ho jayegi.Default value sirf ek "backup" ki tarah hoti hai. Jab tak aap koi nayi value nahi dete, tab tak Python backup (default) use karta hai; jaise hi aap nayi value dete hain, woh backup ko chhod kar aapki di hui value le leta hai.

# Example Se Samjhein:
def student(name, age=18):   # Yahan age=18 default (backup) value hai
    print("Name:", name, "| Age:", age)

# Case 1: Age pass NAHI ki -> Default value (18) chalegi
student("Kshitij")
# Output: Name: Kshitij | Age: 18

# Case 2: Age pass KAR DI (21) -> Aapki pass ki hui value (21) chalegi
student("Kshitij", 21)
# Output: Name: Kshitij | Age: 21



# Ek Zaroori Rule Yaad Rakhein (Syntax Rule):

# Function banate waqt default parameter hamesha aakhir (right side) mein likha jaata hai, non-default parameter ke baad:
# • Sahi: def student(name, age=18):
# • Galat (SyntaxError): def student(age=18, name): (Kyunki Python confuse ho jayega ki pehli value age mein daalni hai ya name mein).

###Jab aap function call karte waqt nayi value bhejte hain, toh woh sirf us ek function call ke liye local variable mein use hoti hai. Jaise hi woh function call khatam hota hai, agle call ke liye default value wapas waisi hi milti hai.


###### 4. Variable-length positional arguments — (*args)
## What if you don't know how many arguments will be passed?
## ye tab use hota hai jab tumhe nahi pata hai ki kitne argument tumhe yaha pe pass karne hai 

def calculate_sum(*args):
    print(args)
    print(sum(args))

calculate_sum(10, 20)
calculate_sum(10, 20, 30, 40)

# output: 
# (10, 20)
# 30
# (10, 20, 30, 40)
# 100

#Important:
# - *args collects extra positional arguments into a tuple.
# - The name args is not mandatory. The * is what matters.


##### 5. Variable-length keyword arguments — **kwargs
## Used when you want to accept multiple keyword arguments.

def student_details(**kwargs):
    print(kwargs)

student_details(
    name="Kshitij",
    age=21,
    course="CSE"
)

# Output:
# {'name': 'Kshitij', 'age': 21, 'course': 'CSE'}

### **kwargs collects keyword arguments into a dictionary.

# Remember:

# Syntax	        Collects into

# *args	        Tuple
# **kwargs	    Dictionary



#### E. Return values

# This is one of the most important concepts.

# Look at these two functions.


# Example 1: Using print()
def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)

# Output:
# 30
# None

# Why None?   = Because print() only displays the value. It does not return it.


# Example 2: Using return
def add(a, b):
    return a + b

result = add(10, 20)
print(result)

# Output: 30

## The return statement sends the result back to the caller.



###### Note: A function without an explicit return statement returns None.


##### F. Multiple return values 
## Python allows you to return multiple values.
def calculate(a, b):
    total = a + b
    difference = a - b

    return total, difference

result = calculate(20, 10)

print(result)

# Output:  (30, 10)

##### Python packs these values into a tuple.
## You can unpack them:
total, difference = calculate(20, 10)

print(total)
print(difference)



### G. Local and global variables

## Local variable: Defined inside a function.
def greet():
    message = "Hello"
    print(message)

greet()


# You cannot normally access message outside that function.

# Global variable: Defined outside a function.
name = "Kshitij"

def greet():
    print(name)

greet()

# Output: Kshitij

# To reassign a global variable inside a function, use global:

count = 10

def update():
    global count
    count = 20

update()
print(count)

# Output : 20

## In professional code, prefer returning new values or using explicit state management rather than modifying global variables unnecessarily.




###J. Industry usage: Why are functions important?
# In AI/ML projects, functions help separate different responsibilities.

# For example, an ML pipeline:


def load_data(path):
    """Load the dataset."""
    pass

def preprocess_data(data):
    """Clean and prepare the dataset."""
    pass

def train_model(data):
    """Train the machine learning model."""
    pass

def evaluate_model(model, test_data):
    """Evaluate model performance."""
    pass


##Each function has a separate responsibility.

##This makes projects easier to test, debug, reuse, and maintain.