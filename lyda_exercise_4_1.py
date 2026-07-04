# Instruction:

# Create a dictionary called pets with at least 3 pets
# Each pet's name should be a key

# The value should be another dictionary with "type" and "age"

# Example: {"Fluffy": {"type": "cat", "age": 2}, "Bella": {"type": "dog", "age": 4}}

# Add a new pet to your dictionary
# Update one pet's age
# Remove one pet from your dictionary
# Print all pets with their information in a nice format

# Expected Output:
# My Pets:
# - Fluffy (cat), 2 years old
# - Bella (dog), 5 years old
# - Daisy (bird), 1 year old

# Start Practice
# Create a dictionary called pets with at least 3 pets
pets = {
    "Fluffy": {"type": "cat", "age": 2},
    "Bella": {"type": "dog", "age": 4},
    "Lyda": {"type": "rabbit", "age": 1}
}

# Add a new pet
pets["Daisy"] = {"type": "parrot", "age": 3}

# Update one pet's age
pets["Bella"]["age"] = 5

# Remove one pet
del pets["Lyda"]

# Print all pets with their information
print("Pet Information:")
for name, info in pets.items():
    print(f"{name}:")
    print(f"Type: {info['type']}")
    print(f"Age: {info['age']} years old")

# Make the senctences
for name, info in pets.items():
    print(f"{name}({info['type']}), {info['age']} year old.")
