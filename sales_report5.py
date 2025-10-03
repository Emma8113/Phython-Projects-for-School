# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 14:28:10 2024

@author: og2360lu
"""

# This program displays the total of the
# amounts in the sales_data.txt file.

def main():
    # Initialize an accumulator.
    total = 0.0
    
    try:
        # Open the sales_data.txt file.
        infile = open('sales_data.txt', 'r')

        # Read the values from the file and
        # accumulate them.
        for line in infile:
            amount = float(line)
            total += amount

    except Exception as err:
        print(err)
    else:
        # Print the total.
        print(f'{total:,.2f}')
    finally:
        # Close the file.
        print("Closing file")
        infile.close()
        

# Call the main function.
if __name__ == '__main__':
    main()
    print("Statements after main function call")