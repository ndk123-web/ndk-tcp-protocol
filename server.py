import socket

server = socket.socket()

# server file descriptor number
print(server.fileno())

# bind server socket to the 127.0.0.1:8000
server.bind(("127.0.0.1", 8000))

# changes the state only 
server.listen()

# actual while True loop until client request
conn, addr = server.accept()

# connection socket file descriptor number
print("Connection Socket Created By Listening socket", conn.fileno())
print(addr)

# accept first 11 Bytes
data = conn.recv(11)
print("Client Data: ", data)

conn.send(b"Hello Client")

# close connection socket
conn.close()

# close listening socket
server.close()