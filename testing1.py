mass= float(input("Enter the object's mass in kilograms: "))
weight = mass* 9.8
print(f"The object's weight is {weight:.2f} newtons.")
if weight> 500:
    print("The object is too heavy. It weighs "
          "more than 500.0 Newtons.")
elif weight< 100:
    print("The object is too light. It weighs "
          "less than 100.0 Newtons.")
    
