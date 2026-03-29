import socket
from Cryptodome.Cipher import AES

key = b'Sixteen byte key'

SERVER_IP = "localhost"
SERVER_PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client.settimeout(5)

client_id = input("Enter Client ID: ")

print("Vote Options:")
print("0-Congress")
print("1-BJP")
print("2-AAP")
print("3-NOTA")

vote = input("Enter Your Vote:")

while vote not in ["0","1","2","3"]:
    print("Enter valid vote")
    vote = input("Enter Your Vote:")

cipher = AES.new(key, AES.MODE_EAX)

ciphertext, tag = cipher.encrypt_and_digest(vote.encode())

packet = client_id.encode() + b"|" + cipher.nonce + tag + ciphertext

packet = bytearray(packet)
packet[5] ^= 1
packet = bytes(packet)

client.sendto(packet,(SERVER_IP,SERVER_PORT))

try:
    data,_ = client.recvfrom(1024)
    msg = data.decode()
    print("Server response:", msg)

    if msg == "ACK":
        data,_ = client.recvfrom(1024)
        print("Results:", data.decode())

except socket.timeout:
    print("No response from server")
