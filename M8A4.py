# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 8 Assignment 4

data_dict = {}
def dictionary_maker(file_path):
    try:
        with open(file_path, 'r') as file:
            for line in file:
                key_value = line.strip().split(':')
                if len(key_value) == 2:
                    key, value = key_value
                    data_dict[key.strip()] = value.strip()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
    return data_dict
def question():
    file_name = input("Enter the name of the data file: ")
    data = dictionary_maker(file_name)
    if data:
        print(data_dict)
question()

