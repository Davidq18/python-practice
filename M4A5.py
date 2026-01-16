# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 4 Assignment 5

food_dict = {'Jim': 'Tacos',
             'Bob': 'Burgers',
             'Janelle': '',
             'Lisa': 'Pizza',
             'Thomas': '',
             'Yolanda': '',
             'Finn': 'Bread',
             }
favfood1 = input("What is Janelle's favorite food? ")
favfood2 = input("What is Thomas's favorite food? ")
favfood3 = input("What is Yolanda's favorite food? ")
food_dict['Janelle'] = favfood1
food_dict['Thomas'] = favfood2
food_dict['Yolanda'] = favfood3
print("Here are the favorite foods:")
for g, key in food_dict.items():
    print(f"{g}'s favorite food is {key}")