#  This program reads sales data from a text file. It stores it as a list,
#  calulates and displays data based off of the values in the file. 

# define the main function to execute the program
def main():
    try:
        # set the filename variable to the name of the txt file
        filename = "sales_data.txt"
        with open(filename, 'r') as file:  # Open and read the file
            sales = []  # Create an empty list to store sales values

            # Iterate through each line in the file
            for line in file:
              
                    # convert to float and add the value to the list.
                    # remove extra spaces or newlines
                    sales.append(float(line.strip())) 
                

        # Check if the list is empty.
        if not sales:
            # print a message if the list is empty
            print("No valid sales data found.")  
        else:
            # Calculate the minimum sales, maximum sales, total sales,
            # and average sales
            min_sales = min(sales)  # Find the minimum value 
            max_sales = max(sales)  # Find the maximum value 
            total_sales = sum(sales)  # Add all the sales values
            # Divide total sales by number of total values to get the average
            average_sales = total_sales / len(sales)  

            # Display the results 
            print(f"Sales data= {sales}") # print list of sales data
            #print lists showing the maximum, minimum,total, and average sales.
            print() #print blank line 
            print(f"Minimum sales vale= ${min_sales}")   
            print(f"Maximum sales value= ${max_sales:,}")  
            print() #print blank lin$e 
            print(f"Total sales= ${total_sales:,}")  
            print() #print blank line 
            print(f"Average sales value= ${average_sales:,.2f}")  
            
    except ValueError:
        # print error message if data in file cannot be converted to a number. 
       print("Error: The file contains invalid data that cannot "
             " be converted to a number.")
         

    except IOError:
        # handle errors if the file cannot be read
        print("Error: Could not read the file. Please check if it exists"
              " and is accessible.")

# Call the main function to run the program if it is to be executed directly 
if __name__ == "__main__":
    main()
