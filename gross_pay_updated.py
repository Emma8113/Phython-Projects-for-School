# -*- coding: utf-8 -*-
"""
Created on Fri Jan 26 12:39:54 2024

@author: og2360lu
"""

# This program displays gross pay.
# Get the number of hours worked.
hours = int(input('Enter the hours worked this week: '))

# Get the hourly pay rate.
pay_rate = float(input('Enter the hourly pay rate: '))

while(hours > 40 or hours <= 0 or pay_rate <= 0 or pay_rate > 20):
    print("Enter valid data. Hours has to be between 1 and 40",
          "Pay rate has to between 1 and 20")
    
    # Get the number of hours worked.
    hours = int(input('Enter the hours worked this week: '))

    # Get the hourly pay rate.
    pay_rate = float(input('Enter the hourly pay rate: '))
    

# Calculate the gross pay.
gross_pay = hours * pay_rate

# Display the gross pay.
print(f'Gross pay: ${gross_pay:,.2f}')