import socket

# hostname
hostname = socket.gethostname()
# IP Address
ip_address = socket.gethostbyname(hostname)

# ports
ports = [80, 443, 3306, 6379, 8000]

print(f"IP Address: {ip_address}")
print('-'*25)

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((ip_address, port))

    if result == 0:
        print(f"Port: {port} is OPEN")
    else:
        print(f"Port: {port} is CLOSED")

    sock.close()