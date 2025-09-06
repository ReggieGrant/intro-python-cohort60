# Arithmetic 
# Assignments
# Comparison
# Logical
# Identity
# Membership

# Arithmetic Operators - Used to perform mathematical operations

x = 1
y = 2
res = 0

res = x + y  # Addition
print(res)

res = x - y  # Subtraction
print(res)

res = x * y  # Multiplication
print(res)

res = x / y  # Division
print(res)

res = x % y  # Modulus (Remainder)
print(res)

res = x ** y  # Exponentiation
print(res)

res = x // y  # Floor Division
print(res)

print("--------------------")

# Assignment Operators - Used to assign values to variables
x = 5
x += 5  # Equivalent to x = x + 5
x -= 3  # Equivalent to x = x - 3
x *= 3  # Equivalent to x = x * 3
x /= 3  # Equivalent to x = x / 3
print(x)
print("--------------------")

# Comparison Operators - Used to compare two values

# Logical Operators - Used to combine conditional statements
x = 3
y = 10
z = 3
print(x == y and y == z)  # True if both conditions are true
print(x == y or y == z)   # True if at least one condition is true
print(not x == y)  # Negates the result of the condition

print("--------------------")

# Identity Operators - Used to compare the memory locations of two objects
# but if theyre the same value but different memory locations it will return false
x = 3
y = 3
print(x is y)  # True if both variables point to the same object
print(x is not y)  # True if both variables do not point to the same object

print("--------------------")

# Membership Operators - Used to test if a sequence contains a certain value
x = [1, 2, 3, 4, 5] # List
print(3 in x)  # True if 'x' is found in the string
print(9 not in x)  # True if 'x' is not found in the string