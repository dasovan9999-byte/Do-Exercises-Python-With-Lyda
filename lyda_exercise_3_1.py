# Determine whether each kid is allowed or not allowed to access the self-service buffet. For safety reasons, the buffet has a minimum
# height requirement.
# If the kid’s height is 120 cm or higher, they are allowed to access the buffet.
# If the kid’s height is below 120 cm, they are not allowed to access the buffet.

# Please refer to the lists below:
# heights = [135, 110, 128, 99, 142]
# kids = ["Anna", "Ben", "Chris", "Daisy", "Ella"]

# Expected Result:
# Anna is allowed to access the buffet.
# Ben is not allowed to access the buffet.
# Chris is allowed to access the buffet.
# Daisy is not allowed to access the buffet.
# Ella is allowed to access the buffet.

# Start Practice

heights = [135, 110, 128, 99, 142]
kids = ["Anna", "Ben", "Chris", "Daisy", "Ella"]
for kid in range(len(kids)):
    if heights[kid] >= 120:
        print(f"{kids[kid]} is allowed to access the buffet.")   
    else :
        print(f"{kids[kid]} is not allowed to access the buffet.")
