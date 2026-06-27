# For Loop

# writing your first for loop using range
for num in range(5):
    print (f"Value: {num}")
    
# Range ()

# providing the start, stop, and step for the range function
for num in range(2, 10, 2):
    print("Value:{}".format(num))  # will print all evens between 2 and 10
    
    

# printing all characters in a name using the 'in' keyword

name = "John Smith"
for letter in name:
    print (f"Value: {letter}")

# using the continuw statement within a for loop
for num in range(5):
    if num == 3:
        continue
    print (num)
    
# breaking out of a loop using the 'break' keyword
for num in range(5):
    if num == 3:
        break
    print(num)

# settin a placeholder using the 'pass' keyword
for i in range(5):
    #TODO: add code to print number
    pass

for num in range(1, 101):
    if num % 3 == 0:
        print (num)
        
user = input("Put in a word that contains vowels ")

for vowels in user:
    if vowels.lower() in "aeiou":
        print (vowels)