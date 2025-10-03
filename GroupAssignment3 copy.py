import random

def math_quiz():
    # Generate 2 random numbers 
    num1 = random.randint(1,1000)
    num2 = random.randint(1,1000)
    # add the random numbers and print the result
    print(f"{num1}+{num2}")
    
    # Ask for user to input their answer
    user_answer=int(input(" Enter sum of numbers: "))
    
    # calculate the actual sum of the numbers
    actual_answer= num1+ num2
    
    # Check if the user answered correctly
    if user_answer== actual_answer:
        print("Correct answer- Good Work!")
    else:
        print(f"Incorrect... The correct answer is {actual_answer}.")

# Main function to start the program    
def main():
    math_quiz()

# Start the program 
main()