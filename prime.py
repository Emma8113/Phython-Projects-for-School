# This program will check each number 2 through 10
# and display if it is prime or composite 

# Check if number is prime or composite
def is_prime(number):
    # if the number is less than or equal to 1, it is not prime
    if number<=1:
        print(f'{number} is not prime.')
    elif number ==2:
        # 2 is the only even prime number 
        print(f'{number} is prime.')
    else:
        for divisor in range(2, number): # start from 2 and go up to number
        # check if dividing gives a whole number 
        if number/ divisor == int(number/divisor):
            # If divisor is found number is not composite
            print(f'{number} is composite.')
        