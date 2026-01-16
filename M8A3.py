# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 8 Assignment 3
while True:
    try:
        first_num = (input("What is the first number? (or type q to quit) "))
        if first_num == 'q':
            break
        first_num = float(first_num)
        second_num = float(input("What is the first number? (or type q to quit) "))
        answer = first_num / second_num
        print(f"{first_num} / {second_num} is {answer} ")
    except ZeroDivisionError:
        print("You cannot divide by zero")