import socket
import json

SERVER_HOST = "127.0.0.1" #127.0.0.1 Is our local machine.
SERVER_PORT = 6000 #Specifiy which port the server is running on.

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect((SERVER_HOST, SERVER_PORT))

print("Connected to server")

def send_json(client_socket, data): #function for sending data
    client_socket.sendall(json.dumps(data).encode())

def receive_json(client_socket): #function receives data
    return json.loads(client_socket.recv(1024).decode())

while True:
    data = receive_json(client_socket) #receive the data at the beginning of our loop.

    #types of data which can be recieved as well as how to handle them.
    if data["type"] == "welcome":
        name = input(data["message"] + " ")
        send_json(client_socket, {"type": "join", "name": name})

    elif data["type"] == "wait":
        print(data["message"])

    elif data["type"] == "start":
        print()
        print("Game starting!")
        print("Players:", ", ".join(data["players"]))

    elif data["type"] == "question":
        print()
        print("Question:", data["text"])
        answer = input("Your answer: ")
        send_json(client_socket, {"type": "answer", "text": answer})

    elif data["type"] == "score":
        print()
        print("Scoreboard:")
        for name, score in data["scores"].items():
            print(f"{name}: {score}")

    elif data["type"] == "game_over":
        print()
        print("Game Over!")
        print("Final Scores:")
        for name, score in data["scores"].items():
            print(f"{name}: {score}")
        print("Winner:", data["winner"])
        break

#Close the connection once the loop is broken.
client_socket.close()