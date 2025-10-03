# This program will ask the user to enter their age. 
# Based on that number, the program will display if 
# the user is an infant, child, teen, or adult.



# Variables to represent the ages 
infant=1
child_start=1
child_end=13
teen_start= 13
teen_end=20
adult_start= 20

# Get the users age
age=float(input("Enter the person's age: "))

# Calculate the users age based on metrics and display 
# the correct age categorization
if age <=1:
    print("Person is infant")
elif 1<age<13:
    print("Person is child")
elif 20>age>=13:
    print("Person is teen")
elif age>20:
    print("Person is adult")    
