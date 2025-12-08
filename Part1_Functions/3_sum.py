# https://www.w3schools.com/python/python_casting.asp / https://www.w3schools.com/python/python_scope.asp
# Write a function add(a, b) that returns the sum of the two numbers.
# Ask the user for two numbers (as input), convert them to integers, call the function, and print the result.
    
# Write your code here:

def add(a, b):
    return a + b

number_1 = int(input("Enter first number: "))
number_2 = int(input("Enter second number: "))

result = add(number_1, number_2)
print(f"Result: {result}")
