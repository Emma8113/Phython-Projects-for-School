# This program converts Celsius temperatures to Fahrenheit

# Take the Celsius temperature input fom the user 
# Break up long string by using a plus sign 
celsius_input=(input('Enter the temperature in Celsius' +
                     ' and program will display its Fahrenheit equivalent: '))

# Convert input to appropriate data type 
celsius= float(celsius_input) 

# Assign Celsius a value as a variable 
# so that the computer will remember the value
celsius_value=celsius

# Use the Celsius to Fahrenheit conversion
# formula to calulate the temperature   
fahrenheit=(9/5)*celsius+32

# Assign Fahrenheit value as a variable
fahrenheit_value=fahrenheit

# Display the Fahrenheit temperature with 2 digits of precision
# This will show the temperature conversion 
# from Celsius to Farhenheit 
print(f'{celsius_value:.2f} Celsius is'  + 
      f' {fahrenheit_value:.2f} Fahrenheit')
      
     
# print(f' Fahrenheit is: {fahrenheit_value:.2f}')
# print(f'the temperature in Celsius is: {celsius_value:.2f}')