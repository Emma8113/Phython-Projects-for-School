#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jan 23 17:23:38 2025

@authorems 
"""
#Take the Celsius temperature input fom the user 
celsius_input=(input('Enter the temperature in Celsius: '))
#Convert input to appropriate data taype 
celsius= float(celsius_input) 
#store it in a variable 
celsius_value=celsius

#use formula to convert Celsius to Fahrenheit
fahrenheit=(9/5)*celsius+32
#store fahrenheit value in a variable
fahrenheit_value=fahrenheit

#Display the Fahrenheit temperature with 2 digits of precision
print(f'the temperature in fahrenheit is: {fahrenheit_value:.2f}')