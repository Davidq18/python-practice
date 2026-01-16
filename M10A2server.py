# Name: David Quezada
# Student ID: 1021625
# Section: 32659
# Assignment: Module 10 Assignment 2

import socket
s = socket.socket()
print("Welcome to the chatBOT 5000 server.")
port = int(input("What is the listening port: "))
s.bind(('', port))
s.listen()
c, addr = s.accept()
while True:
    data = c.recv(1024).decode()
    if data.lower() == 'q':
        c.close()
        print("chatBOT 5000 server out.")
        break
    else:
        print(f"The client said: {data}")
        reply = data.upper()
        c.send(reply.encode())
        print(f"Sending back: {reply}")
