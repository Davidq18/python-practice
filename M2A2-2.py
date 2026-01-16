# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 2 Assignment 2

g_list = ['Mortal Kombat', 'Contra', 'Streets Of Rage', 'Shinobi', 'Sonic', 'Phantasy Star']
print("Here are the top Sega games: ")
for g in g_list:
    print(g)

removed = str(input("Which one do you think should be removed? "))
g_list.remove(removed)


print("\n" "Here are the new top Sega games: ")
for g in g_list:
    print(g)

