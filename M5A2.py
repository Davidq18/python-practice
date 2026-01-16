# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 5 Assignment 2

start = int(input("Enter the start of the loop: "))
limit = int(input("Enter the start of the loop: "))
num_list = []
current = start
num_list.append(start)
print(f"The current value is {start}")
while current != limit:
    current = current * 2
    if current >= limit:
        break
    else:
        num_list.append(current)
        print(f"The current value is {current}")
lastnum = num_list[-1]
print(f"The last value of current that was less than {limit} was {lastnum}")
