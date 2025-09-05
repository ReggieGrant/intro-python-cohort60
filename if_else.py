# if else statements
# Execute some Logic or instructions if (and only if) the condition it meets 
# we can catch with on else in case that the condition dosent match
# Equals: a == b
# Not Equal: a!= b
# less than: a < b
# greater than: a > b
# less than or equal: a <= b
# greater than or equal: a >= b
age = 24

if age < 100:
    if age < 21:
        print("You're a minor without access!")
    else:
        print("You're young")
elif age == 100:
    print("Congradulation, you got to live a century!")
else:
    print("Sorry, you're getting old!") 

# exercise
x = 8
y = 8
if x == y:
    print("Hello")
else:
    print("welcome")

    x = "Hello"
    y = "hello"

    if x == y:
        print("It's the same word")
    else:
        print("They're different")