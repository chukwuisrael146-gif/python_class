# Dictionaries

# declaring a dictionary variable
empty = {} # empty dictonary
person = {"name": "John Simth"}
    # dictionary with one key/value pair
customer = {
    "name": "morty",
    "age": 26
}                # dictionary wiht two key/value pairs
print(empty)
print(person)
print(customer)

# accessing dictionary information through keys 
print(person["name"])   # accessing information through the key


# Using the Get Method

# using the get method to access dictionary information
person = {"name": "John"}
print(person.get("name"))
print(person.get("age", "Age is not available."))    # get is a secure way to retrieve information

# storing a list within a dictionary and accessing it 
data = {"sports": ["baseball", "football", "hockey", "soccer"]}
print(data["sports"][0])   # first acces the key, then the index

# improperly storing a list within a dictionary
"""
sports = ["baseball", "football", "hockey", "soccer"]
sports_dict = dict(sports)    # will produce error, no key
"""

# proper way of storing a list within a dictionary
sports = ["baseball", "football", "hockey", "soccer"]
sports_dict = dict({"sports" : sports})
print(sports_dict)

# storing a dictionary within alist and accessing it
data = ["John", "Dennis", {"name": "Kirsten"}]
print(data[2])     # the dictionary is in index 2
print(data[2]["name"])   # first access the index, then access the key

# storing a dictionary within adictionary and accessing it 
data = {
    "team": "Boston Red Sox",
    "wins": {"2018": 108, "2017": 93}
}
print(data["wins"])   # will output the dictionary within the wins key
print(data["wins"]["2018"])  # fist access the wins key, then the next key

name = input("Enter your name: ")
age = input("Enter your age: ")

# create a dictionary
person = {
    "name": name,
    "age_str": age,
}

try:
    person["age_int"] = int(age)
except ValueError:
    person["age_int"] = None
    # print("Warning: age must be a number")

print(person)

pizza = {
    'ingredients': ['cheese', 'sausage', 'peppers']
}

for item in pizza['ingredients']:
    print(item)