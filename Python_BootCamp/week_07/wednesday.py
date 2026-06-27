# METHODS

# defining and calling our first class method
class Dog():
    def makeSound(self):
        print("bark")

sam = Dog()
sam.makeSound()

# understanding which methods are accessible via the class itself and class instances

class Dog():
    sound = "bark"
    def makeSound(self):
        print(self.sound)
    def printInfo():
        print("I am a dog.")

Dog.printInfo()  # able to run printInfo method because it does not include self parameter

# Dog.makeSound() would produce error, self in reference to instances only

sam = Dog() 
sam.makeSound()  #able to access, self can reference the instance of sam
# sam.printInfo()    will produce error, instances require the self parameter to access methods


# writing methods that accept parameters
class Dog:
    def showAge(self, age):
        print(age)  # does not need self, age is referencing the parameter not an attribute
        
sam = Dog()
sam.showAge(6)   # passing the integer 6 as an argument to the showAge method


# using methods to set or return attribute values, proper programming practice
class Dog:
    name = ''   # would normally use init method to declare, this is for testing purposes
    
    def setName(self, new_name):
        self.name = new_name     # defclares the new value for the name attribute
        
    def getName(self):
        return self.name         # returns the value of the name attribute
    
sam = Dog()
sam.setName("Sammi")
print(sam.getName())        # prints the returned value of self.name

# incrementing / decrementing attribute valures with methods, best programming practice
class Dog():
    age = 5
    def happyBirthday(self):
        self.age += 1

sam = Dog()
sam.happyBirthday()   # calls method to increment value by one
print(sam.age)     # better practice use getters, this is for testing purposes

# calling a class method from another method
class Dog():
    age = 6
    def getAge(self):
        return self.age
    def printInfo(self):
        if self.getAge() < 10:   # need self to call other method for an instance
            print("Puppy!")

sum = Dog()
sum.printInfo()

# using magic methods 
class Dog():
    def __str__(self):
        return "This is a dog class"

sam = Dog()
print(sam)            # will print the return of the string magic method

class Animal:
    def __init__(self):
        self.species = ""

    # Setter method
    def set_species(self, species):
        self.species = species

    # Getter method
    def get_species(self):
        return self.species


# Create an instance called lion
lion = Animal()

# Call the setter method with "feline"
lion.set_species("feline")

# Print the species using the getter method
print(lion.get_species())

class Person():
    def __init__(self, name):
        self.name = name
        self.age = 0
        
    # setter method 
    def set_age(self):
        self.age = int(input("Enter your age: "))

    # Getter method
    def get_age(self):
        return self.age
    
# Creat an instance of person
person = Person("Israel")

# Ask the user to input their age
person.set_age()

# Output the age in the required format
print(f"You are {person.get_age()} years old.")