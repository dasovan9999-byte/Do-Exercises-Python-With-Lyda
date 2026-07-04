# Exercise 5.1: 
# Instruction:

# Write a Python program that prompt the user to enter their basic information which includes first name, last name, email address,
# and phone number. After the user enter all the information display back using the format example in the expected output below:

# Expected Output:
# Enter your first name: Jake
# Enter your last name: Thomson
# Enter your email address: jakethomson@gmail.com
# Enter your phone number: 012 345 678
# The user information is Jake Thomson, jakethomson@gmail.com, and 012 345 678.

# Start Practice

first_name = input("Enter your first name:")
last_name = input("Enter your last name:")
email_address = input("Enter your email address:")
phone_number = input("Enter your phone number:")

print(f"The user information is {first_name} {last_name}, {email_address}, and {phone_number}.")
