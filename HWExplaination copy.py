# Celsius_temp=float(input('Enter the temperature in' +
#                          ' Celsius and program will display'+
#                          ' its Fahrenheit equivalent: '))

# Fahrenheit_temp= (9/5)* Celsius_temp + 32.0

# print(f'{Celsius_temp} Celsius is {Fahrenheit_temp:.2f}' +
#       ' Fahrenheit')
     


#Cookie problem camelCase
totalCookies= 40
totalServings= 10
caloriesPerServing= 300

#calculate cookies per serving
cookiesPerServing= totalCookies/totalServings

# calculate calorie per cookie
caloriesPerCookie= caloriesPerServing/cookiesPerServing

#Ask user how many cookies they ate 
cookiesUserAte= int(input('How many cookies did you eat = '))


#calculate total calories consumed
totalCaloriesConsumed= caloriesPerCookie * cookiesUserAte

#Display total calories consumed by user
print(f'You consumed {totalCaloriesConsumed} by eating {cookiesUserAte} cookies') 