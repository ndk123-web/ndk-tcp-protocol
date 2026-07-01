import socket

client = socket.socket()

print("Client FD:", client.fileno())

client.connect(("127.0.0.1", 8000))

request = b"""
METHOD: GET_DATA
PATH: /posts
PAYLOAD: Ndk Wants All Posts
"""

client.send(request)

response = client.recv(1024)

print()
print("========== SERVER RESPONSE ==========")
print(response.decode())
print("=====================================")

client.close()