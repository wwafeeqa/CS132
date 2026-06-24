from socket import *
import sys

host = sys.argv[1]
port = int(sys.argv[2])
filename = sys.argv[3]

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((host, port))

request = f"GET /{filename} HTTP/1.1\r\nHost: {host}\r\n\r\n"
clientSocket.send(request.encode())

response = b""
while True:
    data = clientSocket.recv(4096)
    if not data:
        break
    response += data

print(response.decode())
clientSocket.close()