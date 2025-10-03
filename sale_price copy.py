#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 21 14:50:37 2025

@author: emspre
"""
#This item gets an items original price and
#calculates i's sale price wit a 20% discount

#Get the items original price
original_price= float(input("Enter the item's original price: "))

#Calculate the amount of the discount
discount= original_price * 0.2

#calculate the sale price
sale_price= original_price - discount

#Display the sale price
print('The sale price is', sale_price)