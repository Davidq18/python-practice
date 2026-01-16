# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 3 Assignment 1

num_list = list(range(0,2000))
listed = []
listed.append(num_list)
start_int = int(input("What is the first number? "))
end_int = int(input("What is the second number? "))
listed = num_list[start_int:end_int]
total_int = sum(listed)
lark = (len(listed) * 2)
for numb in listed:
    sum_int = total_int + lark
print(f"The total value of numbers from {start_int} to {end_int} is {sum_int}")