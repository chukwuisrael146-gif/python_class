# Lists

# declaring a list of numbers
nums = [5, 10, 15.2,20]
print (nums)

# accessing elements within a list
print (nums[1])  # will output the value at index 1 = 10
num = nums[2]  # saves index value 2 into num
print (num)

# declaring a list of mixed data types

num = 4.3
data = [num, "Word", True]  # the power of data collection
print (data)

# understing lisst within lists
data = [5, "book", [34, "hello"], True]  #list can hold any type
print (data)
print (data[2])

# Using double bracket notation to access lists within lists.

print (data [2][0])  # will output 34
inner_list = data[2]  # inner list will equal [34, "hwllo"]
print (inner_list[1])  # will output "hello"

# changing values in a list through index
data = [5, 10, 15, 20]
print (data)
data [0] = 100   # changing the value at index 0 - (5 to 100)
print (data)

# understanding how lists are stored
a = [5, 10]
b = a
print (f"a: {a}\t b: {b}")
print (f"Location a[0]: {id(a[0])}\t Location b[0]: {id(b[0])}")
a[0] = 20      # re-declaring the vale of a[0] also changes b[0]
print (f"a: {a} \tb: {b}")


# Copying a list

# using [:] to copy a list
data = [5, 10, 15, 20]
data_copy = data[:] # a single colon copies the list
data[0] = 50
print (f"data: {data}\t data_copy: {data_copy}")

mylist = [15, 10, 25, 30]
mylist_copy = mylist.copy() # using the copy method to copy a list
mylist[0] = 100
print (f"mylist: {mylist}\t mylist_copy: {mylist_copy}")

sports = ["baseball", "basketball", "football", "hockey"]

print (f"I like to play {sports[0]} , {sports[1]}, {sports[2]}, and {sports[3]}")

names = ["John", "Abraham", "Sam", "Kelly"]

print (f"{names[0][0]}, {names[1][0]}, {names[2][0]}, {names[3][0]}")
