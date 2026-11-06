# Program Name: programB.py
# Course: IT3883/Section w01
# Student Name: Kenyatta White
# Assignment Number: Assignment 4
# Due Date: 11/06/2026
# Purpose: this is the server side. it waits for program a to connect,
#          gets a string, makes it all uppercase, and sends it back.
# Resources: module 4-1 network programming slides (server example),
#geeksforgeeks socket programming in python article https://www.geeksforgeeks.org/python/socket-programming-python/
# youtube python socket tutorial for the client/server setup https://www.youtube.com/watch?v=9ph6UAIluzQ&vl=en

import socket

#same ip and port as program A
HOST = "127.0.0.1"
PORT = 45000

# make tcp socket (ipv4 + stream)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#tie the socket to the ip and port
server.bind((HOST, PORT))

# start listening
server.listen()
print("program b listening on port", PORT)

#this blocks until program a connects
conn, addr = server.accept()
print("connected to", addr)

# string from program a
data = conn.recv(1024)
msg = data.decode()
print("received:", msg)

#making it uppercase
upper_msg = msg.upper()

# send it back
conn.sendall(upper_msg.encode())
print("sent back:", upper_msg)

#close everything
conn.close()
server.close()