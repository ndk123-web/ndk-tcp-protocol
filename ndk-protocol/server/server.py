import socket


def parse_ndk_protocol(data: bytes):
    text = data.decode("utf-8")
    lines = text.strip().split("\n")
    protocol = {}

    for line in lines:
        key, value = line.split(":", 1)
        protocol[key.strip()] = value.strip()

    return protocol


def handle_request(request: dict):

    method = request.get("METHOD")
    path = request.get("PATH")
    payload = request.get("PAYLOAD")

    print()
    print("========= PARSED REQUEST =========")
    print(request)
    print("==================================")

    if method == "GET_DATA":

        return f"""
            STATUS: SUCCESS

            METHOD: {method}

            PATH: {path}

            DATA: You requested data successfully.

            PAYLOAD: {payload}
        """

    elif method == "POST_DATA":

        return f"""
            STATUS: SUCCESS

            METHOD: {method}

            PATH: {path}

            Data Saved Successfully

            PAYLOAD: {payload}
        """

    else:

        return f"""
            STATUS: ERROR

            MESSAGE: Invalid METHOD
        """


server = socket.socket()

print("Listening Socket FD:", server.fileno())

server.bind(("127.0.0.1", 8000))

server.listen()

print("Waiting for client...")

conn, addr = server.accept()

print()
print("Client Connected")
print("Address:", addr)
print("Connected Socket FD:", conn.fileno())

data = conn.recv(1024)

request = parse_ndk_protocol(data)

response = handle_request(request)

conn.send(response.encode())

conn.close()

server.close()