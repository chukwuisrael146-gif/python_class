# Elif statements

# using the elig conditional statement 
x, y = 5, 10
if x > y:
    print ("x is greater than y")
elif x < y:
    print ("x is less than y")
    
# checking more than one elif conditional statement
x, y = 5, 10
if x > y:
    print("x is greater")
elif (x + 10) < y: # checking if 15 is less than 10
    print("x is less")
elif (x + 5) == y: # checking if 10 is equal to 10
    print("equal")
    
# writing multiple conditionals within each other multiple block levels

x, y, z = 5, 10, 5
if x > y:
    print ("greater")
elif x <= y:
    if x == z:
        print ("x is epual to z")  # resulting Output
    elif x != z:
        print ("x is not equal to z") # won't get hit
        
# testing output of two if statements in a row that are both true
x, y, z = 5, 10, 5
if x < y:
    print ("x is less")
if x == z:
    print ("x is equal")
    
# testing output of an if and elif statement that are both true
x, y, z = 5, 10, 5
if x < y:
    print("x is less")
elif x == z:
    print("x is equal to z")
    
# Ask the user to input a number. Type convert that number, and
# use an if/elif statement to print whether it’s higher or lower than 100.

num = input("Enter a number: ")
num = int(num)

if num > 100:
    print ("Your number is higher tha 100")
elif num < 100:
    print ("Your number is lower than 100")


x, y = 5, 10
if x > y:
    print("greater")
elif x < y:
    print("lower")  
    
# Else Statements

# using an else statement
name = "John"
if name == "Jacob":
    print ("Hello Jacob")
else: 
    print (f"Hello {name} !")
    
# writing a full conditional statement with if, elif, else

name = "John"
if name[0] == "A":
    print ("Name starts with an A")
elif name[0]== "B":
    print ("Name starts with a B")
elif name[0] == "J":
    print ("Name starts with J") 
else :
    print ("Name starts with a {}".format(name[0]))
    
    
name = "John"
if name == "Jack":
    print ("Hello Jack")
elif name == "John":
    print(f"Hello {name}")
    
name = "Jack"
if name == "John":
    print("Hello John")
else:
    print (f"Hello {name}")
    
# User Input: Ask the user to input the time of day in military time without a
# colon (1100 = 11:00 AM). Write a conditional statement so that it outputs the
# following:
# a. “Good Morning” if less than 1200
# b. “Good Afternoon” if between 1200 and 1700
# c. “Good Evening” if equal or above 1700

time = input("What is the time? ")
time = int(time)

if time < 1200 :
    print ("Good morning")
elif time > 1200 and time < 1700:
    print ("Good Afternoon")
elif time == 1700 or time > 1700:
    print ("Good Evening")
