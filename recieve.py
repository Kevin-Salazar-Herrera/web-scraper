import socket
import os
import time
import sys
import ipaddress


while True:

	HOST = str(input("Please enter the server IP address: "))
	
	try:
		ipaddress.ip_address(HOST)
		break
		
	except ValueError:
		print("Not a valid ip address, please try again")

while True:

	PORT = input("Please enter a port number to use to connect: ")
	
	try:
		
		PORTY = int(PORT)
		
		if PORTY >= 1 and PORTY <=65535:
			PORT = PORTY
			break
		else:
			print("Unfortunately that is not a valid port. The port must range from 1 to 65535, please try again")
			
	except ValueError:
		print("Invalid port. Please enter an actual number")

many = True

os.system("mkdir results")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
	s.bind((HOST, PORT))
	while many == True:
		s.listen()
		conn, addr = s.accept()
		with conn:
			print(f"Connected by {addr}")
			filename = conn.recv(4096).decode("utf-8")
			print(f"Received file: {filename}")
			
			filenamer = str("results/"+filename)
			
			if filename == "end.txt":
				many = False
				break
				
			with open(filenamer, 'w') as f:
				while True:
					s.listen()
					conn, addr = s.accept()
					with conn:
						fileContent = conn.recv(4096).decode("utf-8")
						f.write(fileContent)
						break
