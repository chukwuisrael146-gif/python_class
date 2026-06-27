# inheriting a class and accessing the inherited method

class Animal():
    def makeSound(self):
        print("roar")
class Dog(Animal):        # inheriting animal class
    species = "Canine"

sam = Dog()
sam.makeSound()  # accessible through inheritance
lion = Animal()
# lion.species         now accessible, inheritance does not work backwards


# using the super() method to declare inherited attributes
class Animal():
    def __init__(self, species):
        self.species = species

class Dog(Animal):
    def __init__(self, species, name):
        self.name = name
        super().__init__(species)  # using super to declare the species attribure defined in Animal
        
        
sam = Dog("Canine", "Sammi")
print(sam.species)