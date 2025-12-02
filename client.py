import socket

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 8080))
    msg = None

    while msg != "exit":
        msg =  input("Enter message: ")
        client.sendall(msg.encode())
        data = client.recv(1024)
        print(f"Server echoed: {data.decode()}")

if __name__ == "__main__":
    main()