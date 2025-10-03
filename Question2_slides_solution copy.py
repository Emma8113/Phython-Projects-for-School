# -*- coding: utf-8 -*-
"""
Created on Tue Mar  5 13:14:30 2024

@author: og2360lu
"""
import matplotlib.pyplot as plt

year = [2020, 2021, 2022, 2023, 2024]
student_enrolled = [1000, 1200, 1400, 2500, 2300]

plt.plot(year, student_enrolled)
plt.title("Year vs. Student enrolled")
plt.xlabel("Year")
plt.ylabel("Student enrolled")
plt.xticks(year)
plt.yticks([1000, 1200, 1400, 1600, 1800, 2000, 2200, 2400, 2600])
plt.show()