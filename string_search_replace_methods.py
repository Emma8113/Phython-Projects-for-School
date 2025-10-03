# -*- coding: utf-8 -*-
"""
Created on Sat Mar 16 17:12:18 2024

@author: og2360lu
"""

# endswith returns true when string end with specified substring and false otherwise
filename = input("Enter the filename: ")
if filename.endswith(".txt"):
    print("That is the name of a text file")
elif filename.endswith(".py"):
    print("That is the name of a python source file")
elif filename.endswith(".doc"):
    print("That is the name of a word processing document")
else:
    print("Unknown file type")
    
#startswith returns true when string start with specified substring and false otherwise
filename = input("Enter the filename: ")

if filename.startswith("sales_data"):
    print("Correct file name")
else:
    print("Wrong file name")
    
# method 'find' searches for a specified substring within a string. the method
# returns the lowest index of the substring if it is found. Else returns -1.
string = "Four score and seven years ago"
position = string.find("seven")

if position != -1:
    print("Word 'seven' found at index",position)
else:
    print("Word 'seven' not found")
    
# method 'replace' finds all occurences of old string and replaces
# it with new string
string = "Four score and seven years ago"
new_string = string.replace("years","days")
print(new_string)