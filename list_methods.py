# -*- coding: utf-8 -*-
"""
Created on Thu Feb 22 21:54:33 2024

@author: og2360lu
"""

names = ['Jill', 'Jim', 'John']

#append an item
names.append('Jasmine')
print(names)

# find index of an item
index = names.index("Jim")
print("Index=",index)
names[index]="Jane"
print(names)

# insert an item in list
names.insert(0,"Joe")
print(names)

# sort items in list
numbers = [ 6,5,0,-3,-9]
numbers.sort()
print(numbers)

names.sort()
print(names)

# remove an item from list
names.remove("Joe")
print(names)

# reverse the items in a list
names.reverse()
print(names)

# delete an item from list
del names[2]
print(names)

# find min and max in a list
print("Minimum in numbers list is: ",min(numbers))
print("Maximum in numbers list is: ",max(numbers))

print("total of list is:",sum(numbers))