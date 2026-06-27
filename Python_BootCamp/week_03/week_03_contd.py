# IF STATEMENTS

# using  an if statement to only run code if the condition is met 

x, y = 5, 10
if x < y:
    print("x is less than y")
    
# checking user input
ans = int (input("What is 5 + 5? "))
if ans == 10:
    print ("You got it right!")
else :
    print ("Wrong")

# using the keyword 'and' in an 'if' statement
x, y, z = 5, 10, 5
if x < y and  x == z:
    print("Both Statements were true")
    
# using the keyword 'or' in an 'if statement'
x, y, z = 5, 10, 5
if x < y or x != z:
    print ("One or both statements were true")

# using the key word 'not' whithin an 'if statement'
flag = False  #same as saying it not true
if not flag:
    print ("flag is false")
    
# Using the keyword "in"  within an "if statement"

word = "Baseball"
if "b" in word:
    print (f"{word} contains the letter b")
    
# Using the keyword "not in" within an "if statement"
if "x" not in word:
    print (f"{word} does not contain the letter x")
    
# checking inclusion in user input

ans = input("What is your favorite color? ")
if "es" in ans:
    print ("Your favorite color contains the letters es")
if "es" not in ans:
    print ("Your favorite color does not contain the letters es")

# checking if the user input  reply ends in "ing" using slicing

ans = input("What is your favorite activity? ")
# if ans[-3:] == "ing":
#     print ("Your favorite activity ends in ing")
# else:
#     print ("Your favorite activity does not end in ing")
    
if "ing" not in ans[-3:]:
    print ("your answer does not end with 'ING'")
else:
    print("Your answer contains 'ING' ")
    
# Checking Equalityy
word1 = input("Enter a word: ")
word2 = input("Enter another word: ")

if word1.lower() == word2.lower():
    print ("The words are the same")
else: 
    print ("The words are different")

# Returning Exponets

num = int(input("Enter a number: "))

if num < 10:
    print ("Squared:", num **2)
else:
    print ("The number is not less than 10")
    
# Arithemetic Expressions for exponets in python

num = 5
print (num ** 2)