# Network Bandwidth Measurement Tool

## Overview

This project implements a Python-based client-server system to measure network bandwidth and latency. It simulates how speed testing tools work by transferring data and analyzing performance.

## Features

* Bandwidth measurement using data transfer
* Latency calculation using ping-pong method
* Multiple runs for reliable results
* Average, minimum, and maximum bandwidth calculation

## How It Works

1. The client sends a fixed amount of data to the server.

2. The server records total data received and time taken.

3. Bandwidth is calculated as:

   Bandwidth = Data Transferred / Time Taken

4. The test is repeated multiple times to improve accuracy.

5. A latency test is performed using a ping request.

## Technologies Used

* Python
* Socket Programming
* Computer Networks fundamentals

## Project Structure

bandwidth-tool/
│── server.py
│── client.py
│── README.md

## How to Run

### Step 1: Run Server

python server.py

### Step 2: Run Client

python client.py

## Notes

* If using the same machine, keep SERVER_IP = "127.0.0.1"
* If using another device, replace with your system IP (e.g., 192.168.x.x)

## Sample Output

Run 1: 480 MB/s
Run 2: 510 MB/s
Run 3: 495 MB/s
Run 4: 500 MB/s
Run 5: 490 MB/s

Average Bandwidth: 495 MB/s
Latency: 2.3 ms

## Future Improvements

* Multi-threaded data transfer
* Graph visualization of results
* Packet loss and jitter analysis
* WAN (internet-based) testing

## Author

Sejal Maurya
