import socket

host = socket.gethostname()
host = socket.gethostbyname(host)
port = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((host, port))

server.listen()

print(f"Server listening on the {host}:{port}")

conn, addr = server.accept()

print(f"Connected by: {addr}")

message = conn.recv(1024)

print(f"Client Says: {message.decode()}")

response = "Welcome to Server!"

conn.sendall(response.encode())

conn.close()
server.close()