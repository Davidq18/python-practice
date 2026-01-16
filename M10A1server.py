import socket
s = socket.socket()
print("Welcome to the chatBOT 3000 server.")
port = int(input("What is the listening port: "))
s.bind(('', port))
s.listen()
c, addr = s.accept()
while True:
    data = c.recv(1024).decode()
    if data.lower() == 'q':
        c.close()
        print("chatBOT 3000 server out.")
        break
    else:
        print(f"The client said: {data.upper()}")