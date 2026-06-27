# Modifying strings in python

text = "hello world!"

print (text.upper())  #conveting to upper case

text = "HELLO WORLD!"
print (text.lower())  #convetting to lower case

text = " Python "

print (text) 
print (text.strip()) # removing white spaces from the beginning and end of the string


text = "I like Java"
print (text)
print (text.replace("Java", "Python")) #replacing a substring with another substring

text = "apple,banna,orange"
print (text.split(",")) # splitting a string into a list of substrings based on a delimiter

first = "Hello"
second = "World"
result = first + " " + second #concatenating two strings with a space in between
second_result = first+second #concatenating two strings without a space in between
print (result)
print (second_result)

name = "Israel"
age = 20

print (f"My name is {name} and I am {age} years old.") #using f-strings to format a string with variables

# String Concatenation and Formatting

# using the operator + to concatenate strings
first_name = "Israel"
last_name = "Chukwu"
full_name = first_name + " " + last_name
print (full_name)

# Concatenating Multiple Strings

greeting = "Hello"
name = "Israel"
message = greeting + ", " + name + "!"
print (message)

# Using +=
text = "Python"
text += " Programming"
print (text)

#Concatenating Strings and Numbers

age = 20
print ("Age:" + str(age))

# Using f-Strings (Recommended)
name = "Israel"
age = 20

print (f"My name is {name} and I am {age} years old.")

# String formatting 

# Using the format() methon
name = "Israel"
print ("Hello, {}!" .format(name))

name = "Israel"
age = 20
print ("My name is {} and I am {} years old." .format(name, age))

# Using Index Numbers
print ("{0} is {1} ")

# Using Placeholder and modifiers
price = 59
txt = f"The price is ${price}"
print (txt)
# displaying the price with 2 decimal places

txt = f"The Price is ${price:.2f}"
print (txt)

# Performing a math operation inside the placeholder

txt = f"The price is {29 * 59} dollars"
print (txt)
