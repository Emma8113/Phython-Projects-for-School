# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 14:40:25 2024

@author: og2360lu
"""

def take_input():
    x = int(input("Enter non-negative number:"))
    if x < 0:
        raise Exception("Sorry, no numbers below zero")
        
def main():
    take_input()
    print("statement after function call")
    
main()