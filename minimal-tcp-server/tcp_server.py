import socket
import threading

class TCPServer:

    def __init__(self, host='localhost', port=6379):
        # create a tcp/ipv4 socket
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # set socket option
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        self.server_socket.bind((host, port))
        self.server_socket.listen(5)
        print(f"Server is listing on {host}:{port}")

    def handle_client(self, conn, addr):
        print(f"connected by: {conn} {addr}")
        try:
            while True:
                data = conn.recv(1024).decode().strip()
                if not data:
                    break

                if data.upper() == 'PING':
                    print(b"+PONG\r\n")
                else:
                    print(b"+ERROR")

        except Exception as e:
            conn.send(f"-ERROR {e}".encode())

        finally:
            conn.close()
            print(f"Disconnected: {addr}")

    def run(self):
        try:
            while True:
                conn, addr = self.server_socket.accept()
                threading.Thread(target=self.handle_client, args=(conn, addr)).start()

        except KeyboardInterrupt:
            print("\n Shutting down server...")

        finally:
            self.server_socket.close()


if __name__ == "__main__":
    server = TCPServer()
    server.run()