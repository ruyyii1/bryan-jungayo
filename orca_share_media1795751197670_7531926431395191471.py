# ==========================================================
#          PYTHON FUNDAMENTALS TUTORIAL PROGRAM
# ==========================================================

print("==========================================================")
print("             PYTHON FUNDAMENTALS TUTORIAL")
print("==========================================================")

print("\nWelcome to the Python Fundamentals Tutorial!")
print("This program will teach you the basic concepts of Python.")

input("\nPress ENTER to start")

# ==========================================================
# LESSON 1: BASIC SYNTAX
# ==========================================================

print("\n==========================================================")
print("LESSON 1: PYTHON BASIC SYNTAX")
print("==========================================================")

print("""
Python syntax is the set of rules used to write Python code.

Some basic Python syntax includes:

print()       - displays output
input()       - gets information from the user
=             - assigns a value
#             - creates a comment
if            - makes a decision
for           - creates a loop
while         - creates a loop
""")

print("Hello, Python!")

name = "Juan"
age = 18

print("Name:", name)
print("Age:", age)

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 2: ARITHMETIC OPERATORS AND EXPRESSIONS
# ==========================================================

print("\n==========================================================")
print("LESSON 2: ARITHMETIC OPERATORS AND EXPRESSIONS")
print("==========================================================")

print("""
Arithmetic operators are used to perform calculations.

+    Addition
-    Subtraction
*    Multiplication
/    Division
%    Modulus
//   Floor Division
**   Exponentiation
""")

a = 10
b = 3

print("a =", a)
print("b =", b)

print("\nAddition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Floor Division:", a // b)
print("Exponentiation:", a ** b)

print("\nExample of an expression:")

result = 5 + 2 * 3

print("5 + 2 * 3 =", result)

print("""
Python follows the order of operations.

5 + 2 * 3
5 + 6
11
""")

input("Press ENTER to continue")

# ==========================================================
# LESSON 3: BASIC INPUT AND OUTPUT
# ==========================================================

print("\n==========================================================")
print("LESSON 3: BASIC INPUT AND OUTPUT")
print("==========================================================")

print("""
INPUT
-----
The input() function allows the user to enter information.

OUTPUT
------
The print() function displays information.
""")

student_name = input("Enter your name: ")

print("Hello,", student_name)

print("\nLet's get your age.")

student_age = int(input("Enter your age: "))

print("You are", student_age, "years old.")

print("\nLet's calculate your age next year.")

next_age = student_age + 1

print("Next year, you will be", next_age, "years old.")

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 4: CONDITIONAL STATEMENTS
# ==========================================================

print("\n==========================================================")
print("LESSON 4: CONDITIONAL STATEMENTS")
print("==========================================================")

print("""
Conditional statements allow a program to make decisions.

The main conditional statements are:

if
elif
else
""")

age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

print("\nLet's check your grade.")

grade = float(input("Enter your grade: "))

if grade >= 90:
    print("Excellent!")
elif grade >= 80:
    print("Very Good!")
elif grade >= 75:
    print("Passed!")
else:
    print("Failed.")

input("\nPress ENTER to continue")

# ==========================================================
# LESSON 5: LOGICAL OPERATORS
# ==========================================================
print("\n==========================================================")
print("LESSON 5: LOGICAL OPERATORS")
print("==========================================================")

print("""
Logical operators are used to combine conditions.

and
- Both conditions must be True.

or
- At least one condition must be True.

not
- Reverses True and False.
""")

print("\nExample of AND:")

age = int(input("Enter your age: "))
has_id = input("Do you have an ID? (yes/no): ")

if age >= 18 and has_id.lower() == "yes":
    print("You are allowed to enter.")
else:
    print("You are not allowed to enter.")

print("\nExample of OR:")

day = input("Enter a day: ")

if day.lower() == "saturday" or day.lower() == "sunday":
    print("It is the weekend!")
else:
    print("It is a weekday.")

print("\nExample of NOT:")

raining