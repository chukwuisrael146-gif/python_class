# working with lists

# checking length 

# checking the number of items within a list
nums = [5, 10, 15]
length = len(nums)   # len() returns an integer
print (length)

# Slicing lists
# accessing specific items of a list with slices
print(nums[1:3])    # will output items in index 1 and 2
print(nums[:2])   # will output items in index 0 and 1
print(nums[::2])   # will print every other index -0,2,4,etc.
print(nums[-2:])  # will output the last two items in list

# Adding items

# adding an item to the back of a list using append
nums = [10, 20]
nums.append(5)
print (nums)    # outputs [10, 20,5]

# adding a value to the beginning of the list
words = ["ball", "base"]
nums.insert(0, "glove")  # first number is the index, second is the value
print (nums)


# Removing Items

# using pop to remove items and saving to variable to use later
itmes = [5, "ball", True]
itmes.pop()       # by default removes the last item
removed_item = itmes.pop(0)  # removes 5 and saves it into the variable
print (removed_item, "\n", itmes)

# using the remove method with a try and excvpt
sports = ["baseball", "soccer", "football", "hockey"]
try:
    sports.remove("soccer")
except:
    print("That item does not exist int he list")
print(sports)

# Working with Numerical lsit data

# Using min, max and sum
nums = [5, 3, 9]
print(min(nums))  # will find the lowest number in the list
print(max(nums))  # will find the highest number in the list
print(sum(nums))  # Will add all numbers in the list and return the sum

# Sorting a list

# using sorted on lists for numerical and alphabetical data
nums = [5, 8, 0, 2]
sorted_nums = sorted(nums)  # save to a new variable to use later
print(nums, sorted_nums)   # the original list is in tact

# sorting a list with .sort() in-place
nums = [5, 0, 8, 3]
nums.sort()   # alters the original variable directly
print (nums)

# Conditionals and lists

# using conditional statements on list

names = ["Jack", "Robert", "Mary"]
if "Mary" in names:
    print("found")  #will run since Mary is in the list
if "Jimmy" not in names:
    print("not found")   # will run sinve Jimmy is not in the list
    
# using conditional to see if a list is empty

nums = [ ]

if not nums:    # could also say "if nums == []"
    print("empty")
    
    
# to check for a list with items you would write the following

# if nums:

# Using For Loops

# using a for loop to print all items in a list
sports = ["Baseball", "Hockey", "Football", "Basketball"]
for sport in sports:
    print (sport)
    
# using the while loop to remove a certain value
names = ["Bob", "Jack", "Rob", "Robert"]
while "Bob" in names:
    names.remove("Bob") # removes all instances of 'Bob'
print (names)

# Removing duplicates

names = ["Bob", "Kenny", "Amanda", "Bob", "Amanda"]

unique_names = []

for name in names:
    if unique_names.count(name) == 0:
        unique_names.append(name)

print(unique_names)


words = []

while True:
    word = input("Enter a word (type 'quit' to stop): ")
    
    if word == "quit":
        break
    
    words.append(word)

# output all items in the list
for w in words:
    print(w)