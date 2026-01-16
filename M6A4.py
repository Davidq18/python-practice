# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 6 Assignment 4

def show_messages(messages_list):
    while messages_list:
        print(messages_list.pop())

my_secondary_messages = []
my_messages = []
message = ''

while message != 'q':
    message = input("What is the next message? (type 'q' to quit) ")
    if message != 'q':
        my_messages.append(message)
        my_secondary_messages.append(message)
    elif message == 'q':
        break

print("First time calling function")
show_messages(my_messages)
print("Second time calling function")
show_messages(my_secondary_messages)