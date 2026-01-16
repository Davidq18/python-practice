# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 4 Assignment 3


games_dict = {}
system_list = []


for bulletin in range(3):
    game = input("What is a great game? ")
    system = input("What system can I play that on? ")
    system_list.append(system)
    games_dict[game] = system


print("That's too many, let's get rid of one")


removed = input("What game should we remove? ")
del(games_dict[removed])


print("The new dictionary is:")

for g, key in games_dict.items():
    print(f"you can play {g} on {key}")







