# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 4 Assignment 2

food_dict = {}
location_dict = []
for question in range(3):
    food = input("What is good to eat? ")
    location = input("What country is that from? ")
    location_dict.append(location)
favorite = input("What dish do you like? ")
if favorite in food_dict == food_dict[0]:
    location = location_dict[0]
elif favorite in food_dict == food_dict[1]:
    location = location_dict[1]
else:
    location = location_dict[2]
print(f"{favorite} is from {location}")