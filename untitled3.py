# Step 1: Ask the user to enter a nonnegative integer
n = int(input("Enter a nonnegative integer: "))

# Step 2: Initialize a variable to store the factorial result
factorial = 1

# Step 3: Use a loop to calculate the factorial
for i in range(1, n + 1):
    factorial *= i  # Multiply the current value of factorial by i

# Step 4: Display the result
print(f"The factorial of {n} is: {factorial}")

