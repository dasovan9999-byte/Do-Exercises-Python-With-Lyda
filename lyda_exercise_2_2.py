# Given the list below, write a Python program that completes the following instructions:
# cities = ["Tokyo", "Paris", "London", "Sydney", "Berlin", "Rome", "Seoul", "Dubai", "New York"]

# Instructions:
# Sort the list of cities in alphabetical order (A–Z) and print the result.
# Print the first and last city after sorting.
# Reverse the order of the list and print it.

# Expected output result:
# ['Berlin', 'Dubai', 'London', 'New York', 'Paris', 'Rome', 'Seoul', 'Sydney', 'Tokyo']
# The first city is Berlin.
# The last city is Tokyo.

# Start Practice

cities = ["Tokyo", "Paris", "London", "Sydney", "Berlin", "Rome", "Seoul", "Dubai", "New York"]

# Sort the list of cities in alphabetical order (A–Z) and print the result
cities.sort()
print(cities)

# Print the first and last city after sorting
print(f'The first city is {cities[0]}.')
print(f'The last city is {cities[-1]}.')

# Reverse the order of the list and print it'
cities.reverse()
print(cities)