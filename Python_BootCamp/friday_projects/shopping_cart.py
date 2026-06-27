# import necessary functions
import os

# global list variable
cart = []

# create functin to add items to cart
def addItem(item):
    os.system('cls')
    cart.append(item)
    print(f"{item} has been added.")

# create function to remove items from cart
def removeItem(item):
    os.system('cls')
    try:
        cart.remove(item)
        print(f"{item} has been removed.")
    except:
        print("Sorry we could not remove that item.")
        
# create a function to show items in cart
def showCart():
    os.system('cls')
    if cart:
        print("Here is your cart:")
        for item in cart:
            print(f"- {item}")
    else:
        print("Your cart is empty")

# creeate function to clear items from cart
def clearCart():
    os.system('cls')
    cart.clear()
    print("Your cart is empty.")
    
# create main function that loops until the user quits
def main():
    done = False
    
    while not done:
        ans = input("quit/add/remove/show/clear: ").lower()

        # base case
        if ans == "quit":
            print("Thanks for using our program.")
            showCart()
            done = True
        elif ans == "add":
            item = input("What would you like to add? ").title()
            addItem(item)
        elif ans == "remove":
            showCart()
            item =  input("What would you like to remove? ").title()
            removeItem(item)
        elif ans == "show":
            showCart()
        elif ans == "clear":
            clearCart()
        else:
            print("Sorry that was not an option.")
main() # run the program