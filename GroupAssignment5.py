

#This program creates a list of numbers provided by the user and
#determines which numbers are greater than a whole number also
#provided by the user.

def main():

    #Create an empty list
    number_list = []

    #Input the length of the list from the user
    list_length = int(input('How many numbers would you like to enter? '))

    #Ask the user to input some numbers
    print('Please enter the numbers you would like to make into ' +
          'a list, one at a time.')

    #Input the numbers using a loop and append them to the list
    for number in range(list_length):
        number_list.append(float(input('Enter a number: ')))

    #Ask the user to input a whole number and assign it
    #to the n variable
    print('Now, please enter a whole number.')

    try:
        n = int(input('Enter a whole number: '))

        #Create another empty list
        bigger_numbers = []

        #Determine which numbers in the number_list list are bigger
        #than the whole number and append them to the empty list
        for number in number_list:
            if number > n:
                bigger_numbers.append(number)

        #Print the results
        print('______________________________\n')
        print('Number:', n)
        print('List of numbers entered:')
        print(number_list)
        print(f'List of numbers larger than {n}:')
        print(bigger_numbers)
        print('______________________________')

    except ValueError:
        print('Error: Must be a whole number.')

if __name__ == '__main__':
    main()
    
def main():
   # Create an empty list to store user inputs
    number_list = []

    # Input the number of elements the user wants to enter
    try:
        list_length = int(input('How many numbers would you like to enter? '))
        if list_length <= 0:
            print("Please enter a positive number of numbers.")
            return  # Exit the function if the input is not valid
    except ValueError:
        print("Please enter a valid integer for the list length.")
        return

    # Prompt the user to input numbers
    print('Please enter the numbers you would like to make into a list, one at a time.')
    for _ in range(list_length):
        while True:
            try:
                number = float(input('Enter a number: '))
                number_list.append(number)
                break  # Break out of the loop if the input is valid
            except ValueError:
                print("Invalid input! Please enter a valid number.")

    # Ask the user for the whole number 'n'
    try:
        n = int(input('Now, please enter a whole number.\nEnter a whole number: '))
    except ValueError:
        print("Error: You must enter a valid whole number.")
        return

    # Filter out the numbers greater than 'n' from the list
    bigger_numbers = [num for num in number_list if num > n]

    # Print the results in the specified format
    print('______________________________\n')
    print(f'Number: {n}')
    print('List of numbers entered:')
    print(number_list)
    print(f'List of numbers larger than {n}:')
    print(bigger_numbers)
    print('______________________________')

if __name__ == '__main__':
    main()