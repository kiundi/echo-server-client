import socket
def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 8080))
    server.listen(1)
    print("Server runnning")

    conn, addr = server.accept()
    print(f"connection from {addr} has been established")

    data = None

    while data != "exit":
        data = conn.recv(1024)
        if not data:
            break
        conn.sendall(data)
    conn.close()
    server.close

if __name__ == "__main__":
    main()