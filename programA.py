# Program Name: programA.py
# Course: IT3883/Section W01
# Student Name: Kenyatta White
# Assignment Number: Assignment 4
# Due Date: 11/06/2026
# Purpose: This is the client side, it asks the user for a string, sends it
#to program b over a socket, then it prints whatever comes back.
# Resources: module 4-1 network programming slides (client example),
#geeksforgeeks socket programming in python article, https://www.geeksforgeeks.org/python/socket-programming-python/
#youtube python socket tutorial for the client/server setup

import socket

# hardcoded ip and port (localhost, port over 40000)
HOST = "127.0.0.1"
PORT = 45000

#asks the user for a string
user_input = input("enter a string: ")

# make a tcp socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#connecting it to program b
client.connect((HOST, PORT))

# turn string into bytes and send it
client.sendall(user_input.encode())

#wait for the reply
reply = client.recv(1024)

# print what came back
print("received from program b:", reply.decode())

#close the socket
client.close()