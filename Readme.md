# TCP Sockets

## File Descriptors (FD)

- A **File Descriptor (FD)** is a small integer returned by the Operating System when a process opens a resource.
- An FD is **not** the socket itself.
- It is simply a **handle (identifier)** that a process uses to refer to a kernel object.
- The kernel maintains a **File Descriptor Table** for every process.

Example:

```text
Python Process

FD 3  ─────► Listening Socket
FD 4  ─────► Connected Socket
FD 5  ─────► File
```

---

## Process Isolation

- Every process has its **own File Descriptor Table**.
- Therefore, file descriptors are **isolated per process**.
- Two different processes can both have `FD = 3`, but they refer to completely different kernel objects.

Example:

```text
Process A

FD 3 ───► Socket A

----------------------------

Process B

FD 3 ───► File B
```

There is no conflict because each process owns its own descriptor table.

---

## Socket

A socket is a **kernel object** that represents one endpoint of a network connection.

A connected TCP socket typically maintains:

- Local IP
- Local Port
- Remote IP
- Remote Port
- TCP State (LISTEN, ESTABLISHED, CLOSED, etc.)
- Send Buffer
- Receive Buffer
- Sequence & Acknowledgment information
- Various TCP timers and metadata

---

## Listening Socket vs Connected Socket

### Listening Socket

Created using:

```python
socket()
bind()
listen()
```

Purpose:

- Waits for incoming TCP connection requests.
- Does **not** exchange application data.
- Calls `accept()` to receive new connections.

---

### Connected Socket

Created by the operating system after a successful TCP handshake.

Purpose:

- Reads incoming data using `recv()`.
- Sends outgoing data using `send()`.
- Represents communication with one specific client.

---

## Send Buffer & Receive Buffer

Each connected socket has two important buffers managed by the kernel.

### Send Buffer

```
Application
    │
send()
    │
    ▼
Socket Send Buffer
    │
TCP
    │
Network
```

`send()` copies data into the socket's **Send Buffer**. TCP then transmits it over the network.

---

### Receive Buffer

```
Network
    │
TCP
    │
Socket Receive Buffer
    │
recv()
    │
Application
```

Incoming data first arrives in the **Receive Buffer**. Calling `recv()` copies data from this buffer into your program.

---

## recv(1024)

```python
data = conn.recv(1024)
```

`1024` specifies the **maximum number of bytes** to read in one call.

It does **not** mean exactly 1024 bytes will be returned.

Examples:

- 11 bytes available → returns 11 bytes.
- 5000 bytes available → returns the first 1024 bytes.
- Remaining bytes stay in the Receive Buffer until the next `recv()` call.

---

## Important Takeaways

- File Descriptor = Handle (integer)
- Socket = Kernel object
- Each process has its own FD table.
- Listening socket accepts new connections.
- Connected socket exchanges application data.
- `send()` writes to the Send Buffer.
- `recv()` reads from the Receive Buffer.
- TCP transports bytes; HTTP is just application data carried inside those bytes.
