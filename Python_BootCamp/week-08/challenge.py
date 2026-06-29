import math

def isPrime(num):
    # Prime number must be greater than 1
    if num <= 1:
        return False
    
    # 2 is the only even prime number
    if num == 2:
        return True
    
    # Eliminate other even numbers
    if num % 2 == 0:
        return False
    
    # Check only odd divisors up to the square root
    for i in range(2, int(math.sqrt(num)) + 1, 2):
        if num % i == 0:
            return False
        
    return True


# Main Program

try:
    number = int(input("Enter a number: "))
    if isPrime(number):
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")
except ValueError:
    print("Must be a number input")