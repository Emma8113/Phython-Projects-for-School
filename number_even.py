# -*- coding: utf-8 -*-
"""
Created on Thu Feb 15 13:07:30 2024

@author: og2360lu
"""

def isEven(number):
    if number % 2 == 0:
        return True
    else:
        return False
    
def main():
    num = int(input("Enter number:"))
    if(isEven(num)):
        print("Number is even")
    else:
        print("Number is odd")
        
main()