# Return statement

# using return keyword to return the sum of two numbers
def addNums(num1, num2):
    return num1 + num2
num = addNums(5.5, 4.5)  # saves returned value into num
print(num)
print(addNums(10, 10))   # dosen't save returned value

# using return to return multiple values
def get_name():
    return "Israel", "Chukwu"
fisrt, last = get_name()
print(fisrt)
print(last)

# Returning True or False

def is_even(num):
    return num % 2 == 0

print(is_even(4))
print(is_even(7))

""" 
TERNARY OPERATOR
A ternary operator is a shorthand Python branching statement. These operations can be used 
to assign values into a variable, or inthis case, deciding what the return from a function:
"""

# shorthand syntax using atenary operator 
def searchList(aList, el):
    return True if el in aList else False
result = searchList([ "one", 2, "three" ], 2)  # result = True
print(result)

# first_name = input("Enter your first name: ")
# last_name = input("Enter your last name: ")

# def full_name():
#     return first_name, last_name
# user_first, user_second = full_name()
# print(f"{user_first} {user_second}")

def full_name(first_name, last_name):
    return first_name +" " + last_name

name = full_name("Israel", "Chukwu")
print(name)

def get_input():
    user_input = input("Enter somethings: ")
    return user_input

# store the returned value in a variable
result = get_input()

#  print the value
print("You entered:",result)