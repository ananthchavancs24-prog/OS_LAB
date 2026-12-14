from socket import *
import threading

serverName = "127.0.0.1"
serverPort = 12000
server_ready = threading.Event()


def run_server():
    serverSocket = socket(AF_INET, SOCK_DGRAM)
    serverSocket.bind((serverName, serverPort))
    print("The server is ready to receive...")
    server_ready.set()

    filename, clientAddress = serverSocket.recvfrom(2048)
    filename = filename.decode("utf-8")

    with open(filename, "r") as file:
        contents = file.read(2048)

    serverSocket.sendto(contents.encode("utf-8"), clientAddress)
    print("\nSent contents of", filename)
    serverSocket.close()


t = threading.Thread(target=run_server)
t.start()

server_ready.wait()
filename = input("\nEnter file name: ")

clientSocket = socket(AF_INET, SOCK_DGRAM)
clientSocket.sendto(filename.encode("utf-8"), (serverName, serverPort))

filecontents, serverAddress = clientSocket.recvfrom(2048)

print("\nReply from Server:")
print(filecontents.decode("utf-8"))

clientSocket.close()
t.join()
