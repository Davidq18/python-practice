# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 4 Assignment 1

g_list = []
fav1 = input("What is your number 1 favorite Playstation game? ")
g_list.append(fav1)
fav2 = input("What is your number 2 favorite Playstation game? ")
g_list.append(fav2)
fav3 = input("What is your number 3 favorite Playstation game? ")
g_list.append(fav3)
for fav, g in enumerate(g_list):
    print(f"Your number {fav+1} favorite game was {g}")