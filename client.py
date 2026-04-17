import socket
import time

SERVER_IP = "127.0.0.1"
PORT = 5001

runs = 5
data_size = 10 * 1024 * 1024  # 10MB

# -------- Bandwidth Tests --------
for i in range(runs):
    client = socket.socket()
    client.connect((SERVER_IP, PORT))

    data = b"x" * data_size

    start = time.time()
    client.sendall(data)
    client.close()
    end = time.time()

    print(f"Run {i+1}: Sent in {end - start:.4f} sec")


# -------- Latency Test (NEW SOCKET) --------
client = socket.socket()
client.connect((SERVER_IP, PORT))

start = time.time()
client.send(b"ping")
client.recv(1024)
end = time.time()

latency = (end - start) * 1000
print(f"Latency: {latency:.2f} ms")

client.close()