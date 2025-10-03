# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 22:14:35 2024

@author: og2360lu
"""

# following method makes two list variables to point to
# same list in memory
list1 = [1,2,3,4]
list2 = list1
print(list1)
print(list2)

list1[0] = 99
print(list1)
print(list2)

# to make two separate copies do following
# method 1
list1 = [3,4,5,6]
list2 = []
for item in list1:
    list2.append(item)
    
list1[0]= 99
print(list1)
print(list2)
    
    
# or method2
list1 = [5,6,7,8]
list2 = [] + list1
print(list1)
print(list2)

list1[0]= 99
print(list1)
print(list2)

# third method
list1 = [10,11,12,13]
list2 = list1[:]

print(list1)
print(list2)

list1[0]= 99
print(list1)
print(list2)
    

    
