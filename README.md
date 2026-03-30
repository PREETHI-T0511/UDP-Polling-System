## Live Polling and Voting System (UDP)

## Overview
This project implements a real-time polling and voting system using UDP sockets. Multiple clients can submit votes to a server, which aggregates the results and broadcasts updated results to all connected clients.
The system demonstrates network communication, encryption, duplicate detection, and packet loss analysis.

## Features
- Real-time voting system
- UDP-based communication
- Custom packet format
- AES encryption for vote security
- Duplicate vote detection
- Corrupted packet detection
- Statistical packet loss analysis
- Result broadcasting to all clients
- Multiple clients supported
- 
## Technologies Used
- Python
- UDP Sockets
- AES Encryption (PyCryptodome)
  
## Project Structure
udp-polling-system
│
├── server.py
├── client.py
├── client_corrupted.py
└── README.md

### server.py
Handles vote collection, decryption, duplicate detection, and result broadcasting.

### client.py
Normal client that submits encrypted votes to the server.

### client_corrupted.py
Client used to simulate corrupted packets for testing failure scenarios.

## How It Works
1. Client encrypts the vote using AES encryption.
2. Client sends a custom UDP packet to the server.
3. Server receives the packet and extracts:
   - Client ID
   - Nonce
   - Authentication Tag
   - Ciphertext
4. Server decrypts the vote using AES.
5. Server checks for duplicate voting.
6. Server updates vote counts.
7. Results are broadcast to all connected clients.
   
## Packet Format
ClientID|nonce|tag|ciphertext

- ClientID → Unique identifier for the client  
- nonce → Random number used in AES encryption  
- tag → Authentication tag for integrity verification  
- ciphertext → Encrypted vote

## Contributors

- Preethi Tatikonda  
- Krassveen Robert
- Dhruva G Hegde
  
## Learning Outcomes
This project demonstrates:
- UDP networking
- Secure communication using AES
- Custom network packet design
- Distributed system communication
- Failure handling in network systems
  
## License
This project is for educational purposes.
