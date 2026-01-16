# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 10 Assignment 2

import socket
s = socket.socket()
host = '127.0.0.1'
print("Welcome to the chatBOT 5000 client.")
port = int(input("What is the connecting port: "))
s.connect(('127.0.0.1', port))
while True:
    message1 = input("Enter message (type 'q' to quit): ")
    s.send(message1.encode())
    if message1 == 'q':
        print('chatBOT 5000 client out.')
        s.close()
        break
    rem = s.recv(1024).decode()
    print(f"Server sent back: {rem}")













