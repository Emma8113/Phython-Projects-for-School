# -*- coding: utf-8 -*-
"""
Created on Thu Feb 15 19:34:14 2024

@author: og2360lu
"""

def write_file():
    infile = open("Test.txt","w")
    
    infile.write("Hello World!!")
    
    infile.close()
    
def read_file():
    infile = open("Test.txt","r")
    
    file_contents = infile.read()
    
    infile.close()
    
    print(file_contents)
    
def main():
    write_file()
    read_file()
    
main()
    
    