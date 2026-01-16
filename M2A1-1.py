# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 2 Assignment 1

g_list = []

first = input("What is your favorite game? ")
g_list.append(first)

second = input("What is your second favorite game? ")
g_list.append(second)

third = input("What is your third favorite game? ")
g_list.append(third)

g_list = (sorted(g_list))

print(f"One of your favorite games is {g_list.pop(0)}")
print(f"One of your favorite games is {g_list.pop(0)}")
print(f"One of your favorite games is {g_list.pop(0)}")



