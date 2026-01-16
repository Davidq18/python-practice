# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 3 Assignment 5

start_int = int(input("What is the first number? "))
end_int = int(input("What is the second number? "))

num_list = list(range(start_int, end_int+1, 5))
print(num_list)
num = start_int
if num in num_list:
    sum_int = 0
for numb in num_list:
        sum_int += numb
print(f"The total value of multiples of 5 from {start_int} to {end_int} is {sum_int}")