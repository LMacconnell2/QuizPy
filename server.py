import socket
import threading
import json
import random

HOST = "0.0.0.0" # 0.0.0.0 says to listen on all netwrok interfaces.
PORT = 6000 # Set our port to 6000 so as to not interfere with my other projects.

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Setting IPv4 with TCP
server_socket.bind((HOST, PORT)) # Define the host and port to listen on.
server_socket.listen(2)# Startup the server and allow a maximum of 2 connections.
print(f"Server listening on {HOST}:{PORT}")

players = []
players_lock = threading.Lock() # Prevents race conditions

#Open our file which contains our questions
def get_questions():
    with open("questions.json", "r") as file:
        json_data = json.load(file)
    return json_data
# Call the function to retrieve the questions
QUESTIONS = get_questions()

TOTAL_QUESTIONS = 3 #Can increase this later

game_questions = []
current_question_index = -1
answered_players = set()

scores = {}



def send_json(conn, data): #This will dump our data into a string, which is then encoded into bytes.
    message = json.dumps(data).encode()
    conn.sendall(message)

def receive_json(conn): #This is a function to decode our data
    data = conn.recv(1024) #define the size of the package.
    if not data:
        return None
    return json.loads(data.decode())

def send_next_question():
    global current_question_index, answered_players

    answered_players.clear()

    question = game_questions[current_question_index]["question"]

    for p in players:
        send_json(p["conn"], {
            "type": "question",
            "text": question,
            "number": current_question_index + 1,
            "total": TOTAL_QUESTIONS
        })

def send_game_over():
    winner = max(scores, key=scores.get)

    for p in players:
        send_json(p["conn"], {
            "type": "game_over",
            "scores": scores,
            "winner": winner
        })

def handle_client(conn, addr): #REquires the client to provide information and prevents invalid connections.
    global current_question_index, game_questions
    print(f"Connected by {addr}")

    send_json(conn, {"type": "welcome", "message": "Welcome! Enter your name."})
    join_data = receive_json(conn)

    if not join_data or join_data["type"] != "join":
        conn.close()
        return  
    player = {
        "conn": conn,
        "addr": addr,
        "name": join_data["name"]
    }

    with players_lock:
        players.append(player)
        player_number = len(players)
        scores[player["name"]] = 0

    if player_number == 1:
        send_json(conn, {"type": "wait", "message": "Waiting for second player"})

    elif player_number == 2:

        game_questions = random.sample(QUESTIONS, TOTAL_QUESTIONS)
        current_question_index = 0

        for p in players:
            send_json(p["conn"], {
                "type": "start",
                "players": [pl["name"] for pl in players]
            })

        send_next_question()
    
    while True:
        data = receive_json(conn)
        if not data:
            break

        if data["type"] == "answer":
            with players_lock:
                if player["name"] in answered_players:
                    continue

                answered_players.add(player["name"])

            if not game_questions or current_question_index < 0:
                continue  # game not ready yet

            correct_answer = game_questions[current_question_index]["answer"]

            if data["text"].strip().lower() == correct_answer:
                with players_lock:
                    scores[player["name"]] += 1
                print(f"{player['name']} answered correctly!")

            # If all players answered, move on
            if len(answered_players) == len(players):
                with players_lock:
                    for p in players:
                        send_json(p["conn"], {
                            "type": "score",
                            "scores": scores
                        })

                    current_question_index += 1

                    if current_question_index < TOTAL_QUESTIONS:
                        send_next_question()
                    else:
                        send_game_over()
        
    with players_lock:
        players.remove(player)

    conn.close()
    print(f"{player['name']} disconnected")

while True:
    conn, addr = server_socket.accept()

    with players_lock:
        if len(players) >= 2:
            send_json(conn, {"type": "error", "message": "Game already full"})
            conn.close()
            continue

    threading.Thread(target=handle_client, args=(conn, addr)).start()