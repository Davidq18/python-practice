# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 5 Assignment 4

orders_list = ['pastrami', 'turkey', 'pastrami', 'ham', 'turkey']
finished_list = []


while finished_list != orders_list:
    finished_list.append(orders_list[-1])
    orders_list.pop(-1)
    if len(orders_list) == 0:
        break
for g in finished_list:
    print(f'I made your {g}')

print("Here are all the sandwiches I made: ")
for a in finished_list:
    print(f'{a}')