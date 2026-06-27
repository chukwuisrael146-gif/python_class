# Manipulating Strings

# Using the title method to capitalize a String
name = "john smith"
print (name.title())
print (name.upper())
print (name.lower())


# replacing an excalmation mark with a period 
words = "Hello there !"
words = words.replace("!", ".")

print (words)

# finding the starting index of our searched item
s = "Look over that way"
print (s.find("over"))

# converting a string into a list of words
s = "These words are seprated by spaces"
print (s.split(" "))
