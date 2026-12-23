import socket

host = socket.gethostname()
host = socket.gethostbyname(host)
port = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((host, port))

message = "Hello Python Client!"

client.sendall(message.encode())

response = client.recv(1024)

print(f"Response from server: {response.decode()}")

client.close()