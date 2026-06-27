bank_db = {}

while True:
    print("\n--- BANK REGISRTATION SYSTEM ---")
    print("1.Register user")
    print("2. View all users")
    print("3. Exit")

    choice = input("Select an option:")
    
    if choice == "1":
        name = input("Enter full name: ")

        acc = input("Enter account number: ")

        #validation: digits only
        if not acc.isdigit():
            print("Error: account number must contain only numbers.")
            continue
        
        # validation: at least 10 digits
        if len(acc) < 10:
            print("Error: account number must be at least 10 digits.")
            continue
        
        # duplicate check (accout number must be unique )
        if acc in bank_db:
            print("Error: account number already exists.")
            continue
        
        # store user
        bank_db[acc] = name
        print("User registered successfully!")
    elif choice == "2":
        if not bank_db:
            print("No users registerd yet.")
        else:
            for acc, name in bank_db.items():
                print(f"Name: {name} | Accout: {acc}")
    elif choice == "3":
        print("Exiting system...")
        break
    else:
        print("Invalid option. Try again.")