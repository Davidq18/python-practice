# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 5 Assignment 1

first_num = int(input("Enter the first number: "))
second_num = int(input("Enter the second number: "))
times = first_num / second_num
times = round(times)
remainder = first_num % second_num
print(f"{second_num} goes into {first_num} {times} times with a remainder of {remainder}")