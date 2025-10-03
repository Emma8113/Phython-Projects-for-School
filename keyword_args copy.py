def main():
    #show the amount of simple interest, using 0.01 as
    #interest rate per period, 10 as the number of periods.
    # and $10,000 as the principle 
    show_interest(rate=0.01, periods=10, principle=10000.0)
    
# The show_interest function displays the amount of 
# simple interest for a given principle , interest rate
#per period, and number of periods 

def show_interest(principle,rate,periods):
    interest= principle * rate * periods 
    print(f'The simple interest will be ${interest:,.2f}.')
    
#Call the main function
main()