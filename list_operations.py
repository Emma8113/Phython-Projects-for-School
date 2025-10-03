# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 16:06:36 2024

@author: og2360lu
"""

even_numbers = [2,4,6,8]
names = ["Molly","Steven","Will"]
info = ["Alicia", 27, 1550.87]

#print(even_numbers[0])

# Repetition
num = 3*[1,2]

# # iterate over list with for loop
for element in even_numbers:
    print(element)
    
# use index to access list elements
print(names[0])
print(names[1])
print(info[2])

# # negative index numbers
print(even_numbers[-1])
print(even_numbers[-2])
print(even_numbers[-3])
print(even_numbers[-4])

# #Index error
# print(even_numbers[-5])

# length of list
size = len(even_numbers)
print("Length of even_numbers list =",size)

# # using len to iterate over the list
for index in range(len(names)):
    print(names[index])

# # changing an element value of list
# info[0]= "Molly"
# print(info)

# concatenate list
nums_names = even_numbers+names
print(nums_names)

info += names
print(info)