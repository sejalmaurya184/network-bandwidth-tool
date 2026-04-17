import socket
import time

server = socket.socket()
server.bind(("0.0.0.0", 5001))
server.listen(5)

runs = 5
results = []

# -------- Bandwidth Runs --------
for i in range(runs):
    print(f"\nWaiting for connection {i+1}...")
    conn, addr = server.accept()

    start = time.time()
    total_data = 0

    while True:
        data = conn.recv(4096)

        if not data:
            break

        total_data += len(data)

    end = time.time()

    time_taken = end - start
    bandwidth = total_data / time_taken

    results.append(bandwidth)

    print(f"Run {i+1}: {bandwidth/1e6:.2f} MB/s")

    conn.close()


# -------- Latency Test --------
print("\nWaiting for latency test...")
conn, addr = server.accept()

data = conn.recv(4096)

if data == b"ping":
    conn.send(b"pong")
    print("Latency test completed")

conn.close()


# -------- Final Results --------
avg_bandwidth = sum(results) / len(results)

print("\n===== FINAL RESULT =====")
print(f"Average Bandwidth: {avg_bandwidth/1e6:.2f} MB/s")
print(f"Min: {min(results)/1e6:.2f} MB/s")
print(f"Max: {max(results)/1e6:.2f} MB/s")