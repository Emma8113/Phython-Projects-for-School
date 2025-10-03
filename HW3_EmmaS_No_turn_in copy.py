# This program uses nested loops to display a pattern

# Define the number of row 
rows=7

# Initialize a variable to keep track of the row number
current_row = 0

## Step 3: Begin a loop to print each row
while current_row <= rows:
    
    # Step 4: Calculate the number of asterisks for the current row
    stars_in_this_row = rows - current_row + 1
# Step 5: Print stars for this row
    star_count = 1
    while star_count <= stars_in_this_row:
        print("*", end="")  # Print one star without moving to a new line
        star_count += 1  # Increase the count of stars printed

    # Step 6: After printing all stars for this row, move to the next line
    print()  # Move to the next line

    # Step 7: Move to the next row by increasing the current row number
    current_row += 1  # Increase the row number to go to the next row