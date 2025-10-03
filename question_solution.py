# -*- coding: utf-8 -*-
"""
Created on Sat Mar 16 19:19:31 2024

@author: og2360lu
"""

def function(string):
    if string.endswith('.com'):
        return True
    else:
        return False
    
def main():
    string = input("Enter a website name:")
    if(function(string)):
        print("Correct website")
    else:
        print("incorrect website name")
        
main()