# -*- coding: utf-8 -*-
"""
Created on Tue Mar  5 14:13:31 2024

@author: og2360lu
"""

even_numbers = (2,4,6,8)
names = ("Molly","Steven","Will")
info = ("Alicia", 27, 1550.87)


# Repetition
num = 3*even_numbers

# # iterate over tuple with for loop
for element in even_numbers:
    print(element)
    
# use index to access tuple elements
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

# length of tuple
size = len(even_numbers)
print("Length of even_numbers tuple =",size)

# # using len to iterate over the tuple elements
for index in range(len(names)):
    print(names[index])

# # # changing an element value of tuple
# info[0]= "Molly"
# print(info)

# concatenate tuple
nums_names = even_numbers+names
print(nums_names)

info += names
print(info)

# convert tuple to list
my_list = list(even_numbers)
print(my_list)

# convert list to tuple
student_names = ['Michael','John','Patrick']
s_names = tuple(student_names)
print(s_names)

