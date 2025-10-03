# -*- coding: utf-8 -*-
"""
Created on Sat Mar  2 16:39:58 2024

@author: og2360lu
"""

import random

names = ['Jenny', 'Kelly','Chloe','Aubrey']

# winner = random.choice(names)
# print(winner)


# selected = random.choices(names,k=3)
# print(selected)

unique_selection = random.sample(names,k=3)
print(unique_selection)