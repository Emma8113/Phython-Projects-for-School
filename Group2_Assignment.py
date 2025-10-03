# This program will display the sum of a series of positive numbers

# Initialize the sum variable
total_sum = 0

# # Ask user for the first number 
number = float(input("Enter a positive number (or a negative number to quit): "))

# Loop until the user enters a negative number
while number >= 0:
   # Add the number to the total sum
    total_sum += number
 
    # Ask the user for another number
    number = float(input("Enter a positive number (or a negative number to quit): "))

# Display the total sum of positive numbers entered
print("The total sum of the positive numbers is:", total_sum)

