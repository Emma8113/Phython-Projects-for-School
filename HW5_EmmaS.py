# This program reads 5 test scores from a file and calculates and displays
# the average.

# Function to calculate the average of five test scores
def calc_average(score1, score2, score3, score4, score5):
    return (score1 + score2 + score3 + score4 + score5) / 5

# Function to determine the grade based on the average score
def determine_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

# Main function to read the scores from the file, calculate 
# the average and determine the grade
def main():
    # Open the file 'scores.txt' in read mode
    infile = open("scores.txt", 'r')
    
   # Initalize an empty list to store the test scores
    scores=[]
   # Read the file contents line by line 
    for line in infile:
        # remove any extra blank lines
        line= line.rstrip('\n')
        if line:   # ensure that the line is not empty 
            score=int(line)  # convert the line to an integer 
            scores+= [score] # Add the score to the list 
             
       # Close the file after reading 
    infile.close()
     
        # Calculate the average score
    average = calc_average(scores[0], scores[1], scores[2], scores[3], scores[4])
   
   # Determine the grade based on the average score
    grade = determine_grade(average)

 # Print the average score to 2 decimals and the grade
    print(f"Average score is: {average:.2f}")
    print(f"Grade is: {grade}")

# Call the main function if script is to be exectuted directly 
if __name__=='__main__':
    main()


