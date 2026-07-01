import socket

# Python asks the OS to create a socket.
# The OS creates a socket object in the kernel.
# The OS returns a File Descriptor (FD).
# Python stores that FD inside the socket object. 
client = socket.socket()

# client.fileno() means file descriptor
print("Client Socket: ", client.fileno());

# just connect it 
client.connect(("127.0.0.1", 8000))

# b means bytes
client.send(b"Hello World")

data = ""

# accept  data 
while True:
    chunk = client.recv(8)
    print("chunk: ",str(chunk))
    
    if not chunk:
        break 
    
    data += str(chunk)

print("Data: ", data)
    