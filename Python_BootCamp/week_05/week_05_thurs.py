# Scope

""" 
In python, ther are three types of scope: Global, function and class.
"""
# where global variables can be accessed
"""number = 5
def scopeTest():
    number += 1    # not accessible due to function level scope
scopeTest()
""" 

# accesing variables defined in a function
def scopeTest():
    word = "function"
    return word
value = scopeTest()
print(value)

# changing list item values by index
sports = ["baseball", "football", "hockey", "basketball"]
def change(aList):
    aList [0] = "Soccer"
print(f"Before Altering: {sports}")
change(sports)
print(f"After Altering: {sports}")

names = ['Bob', 'Rich', 'Amanda']

def changeValue(aList, name, index):
    aList[index] = name
changeValue(names, "Bill", 1)
print (names)