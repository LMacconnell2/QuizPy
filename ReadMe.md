# Overview

Over the past two weeks, I decided to work on a project based on sending information between a server and client(s) over TCP. (IPv4) 

The program(s) written emulate that of a game server and game client. The game is merely a small 3-qestion game of trivia with two players, but every communication between the server and client(s) is sent by turning json into a string, which is then converted to bytes. From there, the bytes are received, decoded back into a string and then turned back into json ofr use in the rest of the program.

{Provide a link to your YouTube demonstration.  It should be a 4-5 minute demo of the software running (you will need to show two pieces of software running and communicating with each other) and a walkthrough of the code.}

[Software Demo Video](https://drive.google.com/file/d/1hvJ7q7JREOPS1G4PqFft5uuiMoq6H40q/view?usp=drive_link)

# Network Communication

The architecture is a very simple client-server setup, with the server hadling the game start, questions, and end and the cient handling user input and displaying information sent by the server.

The program runs on TCP, specifically IPv4 and I currently have it set to use port 6000.

As mentioned above, I am sending json over TCP, but more accurately, the json is turned into a string, which is coded into bytes, which are then sent in packets of up to 1024, then the received bytes are decoded back into a string which is then converted for json so that the program may use the received data.

# Development Environment

My IDE of choice is Visual Studio Code, I also use a number of linting extensions when programming. 
In this project, I used pyLint

I used python for this project, while the language is somewhat limited in its cpabilities, it is also extremely easy to set up and run, perfect for a simple learning project like this one.

As for libraries used, I opted for JSON, Sockets, Threading and Random. All of which are available by default with python 3.

# Useful Websites

* [HowToGeek](https://www.howtogeek.com/190014/htg-explains-what-is-the-difference-between-tcp-and-udp/)
* [W3 Schools](https://www.w3schools.com/python/ref_module_socket.asp)
* [ChatGPT 4](https://chatgpt.com/)

* A note on AI usage: I am a believer in having AI help you learn new things, ChatGPT was able to help me learn the overall flow of the server/client's loops and therefore understand why certain snippets of code had to be where they now are. In this regard, AI is very useful. In addition, I like to use AI as my "rubber ducky" when programming, except that it can actually respond. By doing so, troubleshooting becomes easier as AI can help me identify potential culprits of a bug that I may have overlooked.

# Future Work

If I were to continue this program, I would do the following: 
* Allowing for a much larger amount of players, using a "ready" button for the first player to start the game.
* Include categories for questions, maybe even making the game a bit more like jeopardy.
* I would be curious to try and make a UI for this little game, Tkinter would likely make it fun.