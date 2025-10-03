def main():
    random_numbers()

def random_numbers():
    #Generate two random numbers between one and one thousand
    number1 = random.randint(1, 1000)
    number2 = random.randint(1, 1000)
    #Assign the correct_answer variable to the sum of the numbers
    correct_answer = number1 + number2
    #Display the two numbers formatted as an addition problem
    print(f'  {number1:>3,d}')
    print(f'+ {number2:>3,d}')
    #Ask the user to enter the sum of the numbers
    user_answer = int(input('Enter sum of numbers: '))
    #Determine if the answer is correct or incorrect
    #and print a message either congratulating the user
    #or showing the correct answer
    if user_answer == correct_answer:
        print('Correct! Good work.')
    else:
        print('Incorrect... The correct answer is', correct_answer)
   
#Call the function
random_numbers()