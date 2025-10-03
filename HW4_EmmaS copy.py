# This program displays and calculates the time and falling distance 
# of an object at a specific time. 



# Function to calculate and display falling distance based on time (t) in seconds 
def falling_distance(time_in_seconds):
    gravity = 9.8  
   
    # calculate the falling distance using the formula
    # distance =0.5 * (gravity) * (time_in_seconds ** 2)
    distance = 0.5 * gravity * (time_in_seconds**2) 
    
    # display the time and distance 
    print(f"{time_in_seconds} seconds \t\t {distance:.2f} meters") 

# Main function to call falling_distance for times 1 through 10
def main():
    # Print the header
    print(f'{"Time"} \t\t {"Falling Distance"}')
    print("-" *30 )
    
    # Loop through times 1 to 10 and call falling_distance to print the result
    for time_in_seconds in range(1, 11):
        falling_distance(time_in_seconds)

# Call the main function
main()



