import socket
s = socket.socket()
host = '127.0.0.1'
print("Welcome to the chatBOT 3000 client.")
port = int(input("What is the connecting port: "))
s.connect(('127.0.0.1', port))
while True:
    message1 = input("Enter message (type 'q' to quit): ")
    s.send(message1.encode())
    if message1 == 'q':
        print('chatBOT 3000 client out.')
        s.close()
        break