Python 3.13.1 (v3.13.1:06714517797, Dec  3 2024, 14:00:22) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
>>> # This program converts Celsius temperatures to Fahrenheit
... 
>>> # Take the Celsius temperature input fom the user
>>> celsius_input=(input('Enter the temperature in Celsius' +
...                      ' and program will display its Fahrenheit equivalent: '))
Enter the temperature in Celsius and program will display its Fahrenheit equivalent: 34
>>> # Convert input to appropriate data type 
... celsius= float(celsius_input)
>>> 
>>> # Assign Celsius a value as a variable
>>> celsius_value=celsius
... 
>>> # Use the Celsius to Fahrenheit conversion
... # formula to calulate the temperature   
... fahrenheit=(9/5)*celsius+32
>>> 
>>> # Assign Fahrenheit value as a variable
... fahrenheit_value=fahrenheit
>>> 
>>> # Display the Fahrenheit temperature with 2 digits of precision
... # This will show the temperature conversion 
... # from Celsius to Farhenheit 
... print(f'{celsius_value:.2f} Celsius is'  + 
