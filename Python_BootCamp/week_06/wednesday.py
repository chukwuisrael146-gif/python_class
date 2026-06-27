# declaring a tuple
t1 = ("hello", 2, "hello")  # with parens
t2 = True , 1           # without parens
print(type(t1), type(t2))   # both are tuples
# t1[0] = 1 # will crash, tuples are immutable once declared

# declaring a set
s1 = set([1,2,3,1])    # uses the set keyword and square brackets 
s2 = {4,4,5}             # uses curly brackets, like dictionary

print(type(s1), type(s2))

s1.add(5)        # using the add method to add new items to a set
s1.remove(1)    # using the remove method to get rid of the value 1
print(s1)       # notice when printed it removed the scond "1" at the end

# declaring a frozenset
fset = frozenset([1,2,3,4])
print(type(fset))


bank_acct = []

while True:
    acc = input("Enter bank account number (or type 'done' to finish): ")

    if acc.lower() == "done":
        break
    
    #  Validation: must be a number
    if not acc.isdigit():
        print("Error: account number must contain only numbers. Try agian.")
        continue
    
    # check length (at least 10 digits)
    if len(acc) < 10:
        print("Error: account number must be up to 10 digits.")
        continue
    
    # check duplicates
    if acc in bank_acct:
        print("Error: duplicate account number not allowed.")

    # if all checks pass , store it 
    bank_acct.append(acc)

# convert list to frozenset
accounts_set = frozenset(bank_acct)

print(accounts_set)

nums = [3, 4, 3, 7, 10]

unique_nums = set(nums)

print(unique_nums)
