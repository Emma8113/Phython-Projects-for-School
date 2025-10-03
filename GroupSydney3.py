import random

# Function for the math quiz
def math_quiz():
    num1 = random.randint(1, 999)
    num2 = random.randint(1, 999)
    
    print(f"What is {num1} + {num2}?")
    
    user_answer = int(input("Your answer: "))
    
    correct_answer = num1 + num2
    
    if user_answer == correct_answer:
        print("Correct! Well done!")
    else:
        print(f"Oops! The correct answer is {correct_answer}.")

# Main function to start the program
def main():
    math_quiz()

# Start the program
main()