### Control flow: if / else, loops (for, while)
#Control flow determines the order in which Python executes statements.

# Normally, Python executes code from top to bottom. Control flow allows us to make decisions and repeat instructions.

# We'll cover:
# 1. if, elif, else
# 2. for loop
# 3. while loop
# 4. break, continue, pass
# 5. Nested conditions and loops

# A. Conditional Statements = if, elif, else

# 1. if statement
# Executes code only when a condition is true.

# 2. if-else statement
# Chooses between two possibilities.

# 3. if-elif-else statement
# Used when you have multiple conditions.
marks = 85
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")



# Python mein curly braces { } nahi hote, 
# balki code blocks ko indentation (4 spaces) se pehchana jaata hai. 
# Agar Python mein else if hota, toh har nayi condition ke saath code right side mein shift (indent) hota chala jaata—jisse code padhna mushkil ho jaata.


# Agar elif nahi hota (Nested else + if):

if marks >= 90:
    print("Grade A")
else:
    if marks >= 70:
        print("Grade B")
    else:
        if marks >= 50:
            print("Grade C")

# elif hone ki wajah se (Seedha aur clean):
if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")


#### Python Mein Shorthand if-else

#Python mein yeh bilkul English sentence ki tarah padha jaata hai: "True wali value do, agar condition sahi hai, warna False wali value do."
# Syntax: <value_if_true> if <condition> else <value_if_false>

age = 20 
status = "Adult" if age >= 18 else "Not Adult" 



##B. Loops in Python
#Loops allow us to execute a block of code repeatedly.
# Without loops:
print(1)
print(2)
print(3)
print(4)
print(5)

# With a loop:
for i in range(1,6):
    print(i)

# Much cleaner!
# 1. For loop
# A for loop iterates over a sequence or iterable.

fruits = ["Apple", "Banana", "Mango"]
for fruit in fruits:
    print(fruit)


# Understanding range() concept
# This is particularly important. = range(start, stop, step)

# | Expression        | Values         |
# | ----------------- | -------------- |
# | `range(5)`        | 0, 1, 2, 3, 4  |
# | `range(1, 6)`     | 1, 2, 3, 4, 5  |
# | `range(2, 11, 2)` | 2, 4, 6, 8, 10 |
# | `range(5, 0, -1)` | 5, 4, 3, 2, 1  |

# Important: The stop value is excluded.



# 2. While loop
# A while loop executes as long as its condition remains true.

count = 1
while count <= 5:
    print(count)
    count += 1;

# How it works:
# 1. Check whether count <= 5.
# 2. Execute the loop body.
# 3. Increase count by one.
# 4. Check the condition again.
# 5. Stop when the condition becomes false.

## Note - Important: If you forget to update the condition variable, you might create an infinite loop.


## C. break, continue and pass
## These three statements control loop execution.

# 1. break
# Immediately terminates the loop.
# Break laga matlb uske age nahi chhalega

# 2. continue
# Skips the current iteration and moves to the next iteration.
# Ek particular part ko skip kar deta hai

# 3. pass
# Does nothing. It acts as a placeholder when Python requires a statement.
# pass aur continue bilkul alag cheezein hain—pass koi fashion me nahi likah hai continue ko hata ke nahi , balki Python ka ek zaroori "placeholder" statement hai.

# pass Kyun Zaroori Hai? (Why Python Needs pass)
# Java ya C++ mein aap ek empty block curly braces { } se bana 
# sakte hain:
# int x = 4
# if (x > 5) {
#     // Khali chhod diya, Java error nahi dega
# }

# Lekin Python mein { } nahi hote, wahan indentation (spaces) chalti hai. 
# Agar aap Python mein if, for, def, ya class likh kar uske neeche kuch nahi likhenge, 
# toh Python IndentationError dega. Us block ko bina error ke khali chhodne ke liye pass likhna padta hai.

for i in range(1, 4):
    if i == 2:
        pass  # Kuch nahi karega, bas aage badhega
    print("Number:", i)

# Output:
# Number: 1
# Number: 2  <-- 2 bhi print hua!
# Number: 3



# Real-Life Use of pass

# Jab aap koi project bana rahe hote hain aur aapko ek empty function ya class ka structure taiyar karna ho (jiska code aap baad mein likhenge), tab pass use karte hain:

def future_feature():
    pass  # Baad mein code likhunga, abhi error mat dena


#D. Nested loops
# Loop ke andhr loop
# E. Practical industry example
# Imagine you are processing customer data in an AI/ML project.

# You want to identify customers eligible for a particular offer.


customers = [
    {"name": "Amit", "age": 25},
    {"name": "Rahul", "age": 16},
    {"name": "Priya", "age": 30},
    {"name": "Neha", "age": 17}
]

for customer in customers:

    if customer["age"] >= 18:
        print(customer["name"], "is eligible")
    else:
        print(customer["name"], "is not eligible")

#This combines:
# - Lists
# - Dictionaries
# - For loops
# - Conditional statements
# These patterns are commonly used in data processing.