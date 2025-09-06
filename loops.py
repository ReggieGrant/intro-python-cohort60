# loops: for, while
# is used for iterating over a sequence (like a list, tuple, dictionary, set, or string)
# keywords: continue - skips the current iteration of a loop break - exits the loop entirely
# for loop is used when the number of iterations is known
# while loop is used when the number of iterations is unknown

students = ["Alice", "Bob", "Charlie", "David", "Eve"]
found = False
iterator = 0

while not found:
    if students[iterator] == "Charlie":
        found = True
        print(f"Hey {students [iterator]} is here!")
    else:
        iterator += 1



print("--------------------")  

fruit_list = ["apple", "banana", "cherry", "orange", "banana"]
for fruit in fruit_list:
    if fruit == "banana":
    
       continue
    else:
        print(fruit)


# Range function - Allows you to generate a sequence of numbers
 

for x in range(10):  # 0 to 5

    for x in range(5,10,1):  # 0 to 5
        print(x)

for x in range(0,len(fruit_list),1):
    print(fruit_list[x])
# mini challenge