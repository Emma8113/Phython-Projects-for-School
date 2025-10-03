# -*- coding: utf-8 -*-
"""
Created on Thu Feb  8 09:59:27 2024

@author: og2360lu
"""

# This program demonstrates mixed keyword arguments.

def main():
    # Show the amount of simple interest using 0.01 as
    # interest rate per period, 10 as the number of periods,
    # and $10,000 as the principal.
    r = 0.01
    p = 10
    show_interest(10000, rate=r, periods=p)

# The show_interest function displays the amount of
# simple interest for a given principal, interest rate
# per period, and number of periods.

def show_interest(principal, periods, rate):
    interest = principal * rate * periods
    print(f'The simple interest will be ${interest:,.2f}.') 

# Call the main function.
main()