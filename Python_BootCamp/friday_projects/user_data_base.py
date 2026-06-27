# import all neccessary packages to be used import csv
import csv
import os


current_user = ""

# handle user registration and writing to csv
def registerUser():
    with open("users.csv", mode="a", newline="") as f:
        writer = csv.writer(f, delimiter=",")
        
        print("To register, please enter your info:")
        email = input("E-mail: ")
        password = input("Password: ")
        password2 = input("Re-type password: ")
        
        os.system('cls')
        
        if password == password2:
            writer.writerow([email, password])
            print("You are now registered!")
        else:
            print("Something went wrong.Try again,")

# ask for user info and retrun true to login or false if incorrect info 
def loginUser():
    global current_user
    
    print("To ligin, please enter your info: ")
    email = input("E-mail: ")
    password = input("Password: ")

    os.system('cls')

    with open("users.csv", mode="r") as f:
        reader = csv.reader(f)

        for row in reader:
            if row == [email, password]:
                current_user = email
                print("You are now logged in!")
                return True
        print("Something went wrong, try again.")

def changePassword():
    global current_user
        
    current_password = input("Enter your current password: ")
    new_password = input("Enter your new password: ")
    confirm_password = input("Re-enter your new password: ")

    if new_password != confirm_password:
        print("New passwords do not match!")

    users = []

    with open("users.csv", mode="r") as f:
        reader = csv.reader(f)

        for row in reader:
            if row[0] == current_user:
                if row[1] != current_password:
                    print("Current password is incorrect!")
                    return
                    
                row[1] = new_password
                    
            users.append(row)

    with open("users.csv", mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(users)

    print("Password changed successfully!")
            
# variables for main loop
active = True
logged_in = False
current_user = ""

# main loop
while active:
    if logged_in:
        print("1. Logout\n2. Change Password\n3.Quit")
    else:
        print("1. Login\n2. Register\n3. Quit")

    choice = input("What would you like to do? ").lower()
    
    os.system('cls')

    if choice == "2" and logged_in == False:
        registerUser()
    elif choice == "1" and logged_in == False:
        logged_in = loginUser()
    elif choice == "3":
        active = False
        print("Thanks for using our software! ")
    elif choice == "logout" and logged_in == True:
        logged_in == False
        current_user = ""
        print("you are now logged out.")
    elif choice == "2" and logged_in:
        changePassword()
        
    else:
        print("Sorry, please try again!")