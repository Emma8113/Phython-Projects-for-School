#  This program will display a triangle pattern

# Define number of rows wanted 
rows= 7
 
# Outer loop for the number of rows
# runs from row 0 to 6
for row in range(rows):
    #inner loop to print the "*" for the 
    #current row. 
    for asterisk in range (rows-row):
        print("*", end= " ")
        
        # after printing all asterisks in a row,
        # move to the next line 
    print()
    #Add a blank row in between 
    print()