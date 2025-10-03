# -*- coding: utf-8 -*-
"""
Created on Fri Feb 16 08:55:39 2024

@author: og2360lu
"""

def write_file():
    infile = open("num.txt","w")
    
    for count in range(1,11,1):
        infile.write(str(count)+'\n')
        
    infile.close()
    
def read_file():
    infile = open("num.txt","r")
    
    for line in infile:
        num = int(line)
        print(num)
    
def main():
    write_file()
    read_file()
    
main()