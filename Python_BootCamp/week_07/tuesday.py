# Attributes

# how to define a class attribute
class Car():
    sound = "beep"   # all car objects will have this sound attribute and its' value
    color = "red"    # all car objects will have this color attribute and its' value

ford = Car()
print(ford.color)    # known as 'dot syntax'


# changing the value of an attribute
print(ford.sound)       # will output 'beep'
ford.sound = "honk"     # from now on the value of fords sound is honk,this does not affect other instances
print(ford.sound)         # will output 'honk'

# using the init method to give instances personalized attributes upon creation

class Car():
    def __init__(self, color):
        self.color = color         # sets the attribute color to the value passed in
        
ford = Car("blue")    # instantiating a Car class with the color blue
print(ford.color)  

# Instantiating Multipls Objects with __init__()  

# defining different values for multiple instances
class Car():
    def __init__(self, color, year):
        self.color = color       # sets the attribute color to the value passed in
        
        self.year = year
        
ford = Car("blue", 2016)  # create a car object with the color blue and year 2016

subaru = Car("red", 2018)  # create a car object with the color red and year 2018

print(ford.color, ford.year)
print(subaru.color, subaru.year)

# using and accessing global class attributes
class Car():
    sound = "beep"  # global attribute, accessible through the class itself
    def __init__(self, color):
        self.color = "blue"      # instance specifc attribute, not accessible through the class itself

print(Car.sound)          
# print(Car.color)     # won't work, as color is only available to instances of the Car class, not the class itself

ford = Car("blue")
print(ford.sound, ford.color)   # color will work as this is an instance

# Dog class
class Dog:
    # Global (class) attribute
    species = "Canine"

    # Constructor
    def __init__(self, name, breed):
        self.name = name   # instance attribute
        self.breed = breed #  instance attribute
        
# Create two dog objects
dog1 = Dog("Sammi", "Huskey")
dog2 = Dog("Casey", "Chocolate Lab")

# display thier information 
print(f"{dog1.name} is a {dog1.breed} and belongs to the species {dog1.species}.")
print(f"{dog2.name} is a {dog2.breed} and belongs to the species {dog2.species}.")

# Person Class
class Person():
    def __init__(self, name):
        self.name = name
        
# Ask the user for thier name
user_name = input("Enter your name: ")

# Create a person Object
person = Person(user_name)

# Print the person's name
print("Your name is", person.name)