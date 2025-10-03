# This program reads a text file and displays it's contents 

# Define the main function 
def main(): 
    # Print the message at the top 
    print("Enter the name of the file: test.txt") 
    
    # Open the file in read mode 
    infile= open("test.txt", 'r')
    
    # Read all of the lines from the file 
    file_contents = infile.readlines()
    
    # Close the file 
    infile.close()
    
    # Initalize a counter for the line numbers 
    line_number=1
    
    # Iterate over each line in the list 'file_contents' 
    for line in file_contents:
       # Display the line number and file contents. 
       # add end='' to ensure a newline is not added 
       print(f"{line_number}. {line}" , end='')
       # Increase the line number by one for the next line
       line_number += 1
       
# Call the main function if script is to be directly executed    
if __name__ == '__main__':
    main()
    


