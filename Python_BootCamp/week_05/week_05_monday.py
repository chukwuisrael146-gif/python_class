# Creating and calling functions

# writing your first function
def printInfo():             # defines what the function does when called
    print("Name: John Smith")
    print("Age: 45")
printInfo()         # calls the funtion to run
printInfo()         # calls the function again

# perfoming a calculation in a function
def calc():
    x, y = 5, 10
    print (x + y)
calc()   # will run th block of code within calc and output 15

def myName():
    name = (input("What is your Name "))
    print(f"Welcome to python Mr.{name}")
myName()

def pizzaToppings():
    print("Pepperoni")
    print("Mushrooms")
    print("Extra Cheese")
    print()

pizzaToppings()
pizzaToppings()
pizzaToppings()