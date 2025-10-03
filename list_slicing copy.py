# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 17:23:49 2024

@author: og2360lu
"""

numbers = [8,9,10,11,12]

# Assign sliced list to another list
numbers_part = numbers[2:4]

#print the sliced list
print(numbers[2:4])

# start value given, end not given
print(numbers[3:])

# end value given, start not given
print(numbers[:2])

# start end both not given
print(numbers[:])

# # # start end and step size given
numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers[1:8:2])

# negative start value
print(numbers[-5:-2])

