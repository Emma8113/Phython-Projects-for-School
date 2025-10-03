# This shows how there can be a box inside of another box
#indent is important 

# if(a>b):
#     print('Hello')
#     if(b>c):
#         print('hello again')

# This program get s three test scores and displays
# Their average. It congragulates the user if the 
# average is a high score

# The high score variable holds that value that is
# considered a high score
high_score= 95

#Get the three test scores
test1= int(input('Enter the score for test 1: '))
test2= int(input('Enter the score for test 2: '))
test3= int(input('Enter the score for test 3: '))

# Calculate the average test score.
average= (test1 + test2 + test3) / 3
# Print the average 
print(f'The average score is {average}.')

#If the average is a high score,
# Congragulate the user
if average>= high_score:
    print('Congrats')
    print('That is a great average!')