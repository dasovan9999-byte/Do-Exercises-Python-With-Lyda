# Given a basket of fruits, count how many apple is inside based on the list below:
# fruits = ["apple", "orange", "banana", "apple", "apple", "kiwi", "strawberry", "apple"]

# Expected Result:
# There are 4 apples in the basket.
# Note: If there no apple, just output back "There are no apples in the basket."

# Start Practice

fruits = ["apple", "orange", "banana", "apple", "apple", "kiwi", "strawberry", "apple"]

apple_count = fruits.count("apple")

if apple_count > 0:
    print(f"There are {apple_count} apples in the basket.")
else:
    print("There are no apples in the basket.")
