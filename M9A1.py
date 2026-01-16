# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 9 Assignment 1

population_dict = {}
population = []
small_dict = {}
big_dict = {}

while True:
    name_city = input("What is next city? (enter q to quit) ")
    if name_city == 'q':
        break
    population_city = int(input(f"What is the population of {name_city} "))
    population.append(population_city)
    population_dict[name_city] = population_city
small_limit = int(input("What is the largest population for a small town? "))
for city, population_city in population_dict.items():
    if population_city <= small_limit:
        small_dict[city] = population_city
    else:
        big_dict[city] = population_city
with open("populationdata.txt", "w") as file:
    file.write("Big Cities:\n")
    for key, value in big_dict.items():
        file.write(f"{key},{value}\n")
    file.write("Small Towns:\n")
    for key, value in small_dict.items():
        file.write(f"{key},{value}\n")


