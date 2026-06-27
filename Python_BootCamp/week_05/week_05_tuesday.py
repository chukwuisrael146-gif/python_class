# parameters

# passing a single parameter into a function 
def printName(full_name):
    print(f"Your name is: {full_name}")
printName("John Smith")
printName("Amanda")

# passing multiple parameters into a function
def addNums(num1, num2):
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

addNums(5, 8)  # will output 13
addNums(3.5, 5.5)   # will output 9.0

# using a function to square all information
numbers1 = [2, 4, 5, 10]
numbers2 = [1, 3, 5]
def squares(nums):
    for num in nums:
        print(num ** 2)
squares(numbers1)
squares(numbers2)

# setting default parameter values
def calcArea(r, pi=3.14):
    area = pi * (r ** 2)
    print(f"Area: {area}")
calcArea(2)  # assuming radius is the value of 2

# setting default parameter values
def printName(first, last, middle=""):
    if middle:
        print(f"{first} {middle} {last}")
    else:
        print(f"{first} {last}")
printName("John", "Smith")
printName("John", "Smith", "Paul")  # will output with middle name

# explicity assigning values to parameters by referencing the name
def addNums(num1, num2):
    print(num2)
    print(num1)
addNums(5, num2 = 2.5)

# using args parameter to take in a tuple of arbitrary values
def outputData(name, *args):
    print(type(args))
    for arg in args:
        print(arg)
outputData("John Smith", 5, True, "Jess")

# using kwargs parameter to take in a dictionary of arbitrary values
def outputData(**kwargs):
    print( type(kwargs))
    print(kwargs[ "name"])
    print(kwargs[ "num"])
outputData(name = "John Smith", num = 5, b = True)

def starts_with_upercase(word):
    if word[0].isupper():
        return True
    return False

user_word = input("Enter a word: ")
print(starts_with_upercase(user_word))

def display_name(first_name=None, last_name=None):
    if not first_name and not last_name:
        print("No name passed in")
    else:
        print(f"{first_name or ''} {last_name or ''}".strip())

display_name()
display_name("Israel", "Chukwu")
display_name("Israel")

