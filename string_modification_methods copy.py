# -*- coding: utf-8 -*-
"""
Created on Sat Mar 16 13:17:06 2024

@author: og2360lu
"""
# convert string to lower case letters
string = "THIS is long string"
print(string.lower())

# removing all spaces, newlines and tabs removed at beginning of the string
string = "\n\t this is long string \t\n"
print("'"+string.lstrip()+"'")

# remove all instances of char that appear at beginning of the string
string = "this is long string"
print(string.lstrip("t"))

# removing all spaces, newlines and tabs removed at end of the string
string = "\n\t this is long string \t\n"
print("'"+string.rstrip()+"'")

# remove all instances of char that appear at end of the string
string = "this is long string"
print(string.rstrip("g"))

# remove all spaces, newlines and tabs removed at beginning and end of the string
string = "\n\t this is long string \n\t"
print("'"+string.strip()+"'")

# remove all instances of char that appear at beginning and end of the string
string = "\n\t this is long string \t\n"
print("'"+string.strip("\n")+"'")

# convert string to upper case letters
string = "THIS is long string"
print(string.upper())
