# While loops

#  writing your first while loop
health = 10 
while health > 0:
    print(health)
    health -= 1 # forgetting this line will result in infinit loop
    
# using two or more loops together is called a nested loop
for i in range(2):   # oustside loop
    for j in range(3) :    # inside loop
        print (i, j)
        
while True:
    user_input = input("Enter something (type 'quit' to stop) ")
    if user_input == "quit":
        break
    print("You entered:", user_input)
    
game_over = False

while not game_over:
    for i in range(6):  # conts from 0 to 5
        if i == 3:
            game_over = True
            break
        print (i)
        
    