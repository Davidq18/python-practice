# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 2 Assignment 3

uber_list = list(range(100,201,2))


data_list = []
data_list.append(uber_list)

start_slice = int(input("What is the start of your slice? "))
end_slice = int(input("What is the end of your slice? "))

data_list = uber_list[start_slice:end_slice]


data_length = len(data_list)


total_int = sum(data_list)


for slice in data_list:
    average_value = total_int / data_length
print(f"Your slice contains {data_length} values and has an average value of {average_value}")



