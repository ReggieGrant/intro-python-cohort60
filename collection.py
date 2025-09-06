# python collection
# A group of data elements in pyton that allows you to store multiple values in a single variable
# data in a single variable
# list, tuple, set, dictionary, set, arrays

# 1. Lists - Theyre used to store multiple items in a single variable
# and they are defined by square brackets []
# Properties: Lists are ordered, changeable, allows duplicate values and thety are indexed
empty_list = []
print(f"collection data type: {type(empty_list)}")

fruits = ["apple", "banana", "cherry", "orange", "banana"] # this is a list with default values
#.           0          1        2        3        4   - index values
print(f"Empty list: {empty_list}")
print(f"Fruits list: {fruits}")
print(f"Retreiving a value from the list: {fruits[0]}") # accessing an item in the list using its index value
print(f"Length of the list: {len(fruits)}") # getting the length of the list