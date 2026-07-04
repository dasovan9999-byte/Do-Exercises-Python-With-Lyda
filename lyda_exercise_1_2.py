# Write a Python program that print out the following message below and replace the blank with variables that store your name, city, 
# and hobby, here is the message:

# Hello! My name is ______ . I am from ______ . In my free time, I like ______ .
# Note: Use f-string to combine the following message above with each of the variable (name, city, hobby) when you print the message out to the terminal.

# For example:
# name = 'David'
# city = 'Phnom Penh'
# hobby = 'playing chess'
# After that change the value of the hobby to something else and print the statement again after you modify the value, for example:
# hobby = 'karting'

# Expected Output (in terminal):

# Hello! My name is David. I am from Phnom Penh. In my free time, I like playing chess.
# Hello! My name is David. I am from Phnom Penh. In my free time, I like karting.

# Start Practice

name = 'Lyda'
city = 'Phnom Penh'
hobby = 'playing tennis'
print(f'Hello! My name is {name}. I am from {city}. In my free time, I like {hobby}.')
hobby = 'football'
print(f'Hello! My name is {name}. I am from {city}. In my free time, I like {hobby}.')