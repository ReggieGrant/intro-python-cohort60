# simple function
def my_function():
    print("This is my function")

def other_function():
    print("This is another function")

my_function()  # Call the function
other_function()

print("--------------------")

# Function with parameters
def print_full_name(fname, last_name):
    print("This name is:, {fname} {last_name}!")

# function that returns a value
def get_full_name(fname, last_name):    
    return f"{fname} {last_name}"    

# store the returned value in a variable
full_name = get_full_name("Reggie", "Grant")
print(full_name)

def subtract(x, y):
    return x - y
res = subtract(1, 3)
print(res)

print("--------------------")
# mini challenge

def subtract(num1, num2):
    return num1 - num2

# Assign the function to a variable and pass two numbers
res = subtract(30, 30)
print(res)