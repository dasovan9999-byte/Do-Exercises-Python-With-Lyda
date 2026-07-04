# Exercise 5.2:
# Instruction:
# Write a Python program that prompt the user to enter two integer and an arithmetic operator (+, -, *, /), 
# after that compute the final result of the two integer together. please refer to the example below:

# Expected Output:

# Enter the first number: 20
# Enter the second number: 10
# Enter the operator (+, -, *, /): +
# 20 + 10 = 30
# Note: if the user enter other operator the final result should be compute with that operator. 
# For example user enter 20 and 10 as the integer and enter - as the operator, therefore the final result should be 20 - 10 = 10.

# Start Practice
number1 = int(input("Enter the first number:"))
number2 = int(input("Enter the second number:"))

operator = input("Enter the operator (+, -, *, /):")

if operator == "+" :
    result = number1 + number2
    print(f"{number1} + {number2} = {result}")
elif operator == "-" :
    result = number1 - number2
    print(f"{number1} - {number2} = {result}")
elif operator == "*" :
    result = number1 * number2
    print(f"{number1} * {number2} = {result}")
elif operator == "/" :
    result = number1 / number2
    print(f"{number1} / {number2} = {result}")
else:
    print("Invalid operator. Please enter one of the following: +, -, *, /")
 
