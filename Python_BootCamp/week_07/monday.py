# Creating & Instantianting a class

#  creating your first class
class Car():
    pass    # simply using as a placeholder until we add more code tomorrow

# instantiating an object from a class
class Car():      # parens are optional here
    pass

ford = Car()     # creates an instance of the Car class and stores into the variable ford
# print(ford)

# instantiating multiple objects from the same class
subaru = Car()   # creates another object from the car class
print(hash(ford))
print(hash(subaru))   # hash outputs a numerical representation of the location in memory for the variable


class Animals():
    pass

lion = Animals()
tiger = Animals()

print(hash(lion))
print(hash(tiger))

class Bus:
    pass

school_bus = Bus()

print(school_bus)