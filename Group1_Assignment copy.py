# This program will ask the user to enter an object’s mass
# Then the program will calculate the mass and display 
# a message indicating if the object is too light or
# too heavy.

# Get user input for mass
mass= float(input("Enter the object's mass in kilograms: "))

# Calculate the weight using the formula
weight = mass* 9.8

# Display the calculated weight
print(f"The object's weight is {weight:.2f} newtons.")

# Determine if the object is too heavy 
if weight> 500:
    print("The object is too heavy. It weighs "
          "more than 500.0 Newtons.")
    
# Determine if object is too light
elif weight< 100:
    print("The object is too light. It weighs "
          "less than 100.0 Newtons.")

