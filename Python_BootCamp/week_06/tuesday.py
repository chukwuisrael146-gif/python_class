# adding new key/value pairs to a dictionary
car = {"year": 2018}
car["color"] = "Blue"
print(f"Year: {car['year']} \t Color: {car['color']} ")

# deleting a key/value pair from a dictionary
car = {"year": 2018}
try:
    del car["year"]
    print(car)
except:
    print("That key does not exist")
    
# looping over a dictionary via the keys
person = {"name": "John", "age": 26}
for key in person.keys():
    print(key)
    # print(person[key])  # will output the value at the current key
    

# looping over a dictionary via the values 
for value in person.values():
    print(value)
    
# looping over a dictionary via the key/value pair
person = {"name": "John", "age": 26}
for key, value in person.items():
    print("{}: {} ".format(key, value))
    
info = {}

address = input("Enter your address: ")
number = int(input("Enter your number: "))

info["address"] = address
info["number"] = number
for key, value in info.items():
    print(key, ":", value)
    
person = {"name": "John Smith"}
print(person["name"])