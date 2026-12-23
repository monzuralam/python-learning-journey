import socket

# get hostname
hostname = socket.gethostname()
print(hostname)

# get computer ip address
ip_address = socket.gethostbyname(hostname)
print(ip_address)