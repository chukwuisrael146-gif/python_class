# Ask user for calculation to be performed
operation = input("Would you like to add/subtract/multipy/divide? ").lower()
# print (f"You chose {operation}")  # for testinf purpposes 

# ask for numbers, alert order matters for subtracting and dividing 
if operation == "subtract" or operation == "divide":
    print(f"You chose {operation}")
    print("Please keep in mind that the order of you numbers matter.")
    
num1 = input("what is the first number? ")
num2 = input("What is the second number? ")
# print (f"First Number: {num1}")   # for testing purposes
# print (f"Second Number: {num2}")  # for testing purposes

# setup try and except for mathematical operation
try:
    #immeadiatly try to convert numbers into floats
    num1, num2 = float(num1), float(num2)
    # perform operation and print result
    if operation == "add":
        result = num1 + num2
        print (f"{num1} + {num2} = {result}")
    elif operation == "subtract":
        result = num1 - num2
        print (f"{num1} - {num2} = {result}")
    elif operation == "multiply":
        result = num1 * num2
        print (f"{num1} * {num2} = {result}")
    elif operation == "divide":
        result = num1 / num2
        print (f"{num1} / {num2} = {result} ")
    else:
        #else will be hit if they didn't chose an option correctly
        print (f"Sorry, but '{operation}' is not an option.")
except:
    #print error
    print ("Error improper numbers used. Please try agiain")