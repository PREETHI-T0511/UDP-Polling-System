import socket
from Cryptodome.Cipher import AES

key = b'Sixteen byte key' #16 byte 

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) #ipv4 and udp
server.bind(("0.0.0.0",5000)) #binds to any IP address, port number 5000

print("Voting server started")
print("Waiting for votes")

votes = {"0":0,"1":0,"2":0,"3":0}

voted_clients = set() #duplicate packets
clients = [] #ip,port

total_pkts = 0
valid_pkts = 0

while True:

    data, addr = server.recvfrom(1024) #receive from port number 1024
    total_pkts += 1

    if addr not in clients:
        clients.append(addr)

    separator_index = data.find(b"|")
    client_id = data[:separator_index].decode()
    encrypted_data = data[separator_index+1:]

    nonce = encrypted_data[0:16]
    tag = encrypted_data[16:32]
    ciphertext = encrypted_data[32:]

    valid = True

    try:
        cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
        vote = cipher.decrypt_and_verify(ciphertext, tag)
        vote = vote.decode()
        valid_pkts += 1
    except:
        print("Corrupted packet received")
        valid = False

    if valid:

        print("Vote received from Client ID:", client_id)
        print("Vote:", vote)

        if client_id in voted_clients:
            print("Duplicate vote detected from", client_id)
            server.sendto(b"Duplicate vote not allowed", addr)
            continue

        voted_clients.add(client_id)

        if vote in votes:
            votes[vote] += 1

        print("Current votes:", votes)

        server.sendto(b"ACK", addr)

        result = str(votes).encode()

        for c in clients:
            server.sendto(result, c)

    print()
    print("Total Packets:", total_pkts)
    print("Valid Packets:", valid_pkts)
    print("Packet Statistical Loss:", total_pkts - valid_pkts)
