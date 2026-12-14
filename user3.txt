from socket import *
import threading
import time

def server():
    serverName = "127.0.0.1"
    serverPort = 12000

    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.bind((serverName, serverPort))
    serverSocket.listen(1)

    while True:
        print("The server is ready to receive...")

        connectionSocket, addr = serverSocket.accept()
        filename = connectionSocket.recv(1024).decode()

        file = open(filename, "r")
        l = file.read(1024)

        connectionSocket.send(l.encode())
        print("\nSent contents of " + filename)

        file.close()

        connectionSocket.close()


threading.Thread(target=server, daemon=True).start()
time.sleep(0.5)

serverName = "127.0.0.1"
serverPort = 12000
filename = input("\nEnter file name: ")

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

clientSocket.send(filename.encode())
filecontents = clientSocket.recv(1024).decode()

print("\nFrom Server:")
print(filecontents)

clientSocket.close()
