

print ("Hello world from python!")
print (2)
print (True)
print (5+3)

# this a comment 

"""
mutiple 
line 
comment 

"""

#creating varables
name = "Reggie"
age = 38
found = False
last_name = "Grant"
another_age = "50"


print(name)
print(last_name)

#concattenation
#casting -> covert a data type to anoter (e.g srting (str) -> numbers (int))
#or numbers (int) -> string (str)
concatenation_example = "My name is: " + name + " and I'm " + str(age) + "years old"
print("My name is:" + name + " and I'm " + str(age) + "years old")
print("Did he show up to the class? " + str(found))
print(100+int(another_age))

#The f format
#f"" or f"""""
print(f"My name is: {name}, and I'm {age} years old!")
print(f"""
      my name is {name}
      and this is an example
      of triple double quoted f format
      """)

#The type() function helps us to know the data type of the variables
print(type(name))
print(type(found))
print(type(age))

#casting
#helps us to convert different data types
#str() -> convert from any data type to string
#int() -> convert string number to Numeric values
#float() -> convert string number to float type 


#input function?method
#is going to allow us to interact with the terminal and pass some values
#input()
print(input("Enter you name here:"))
print(type(input("Enter you age here:")))

x = int(input("Enter a first value: "))
y = int(input("Enter a second value:"))
print(x+y)