import argparse 
import socket

# THE PHYTON CLI
try:

	open_ports = []

	parser = argparse.ArgumentParser(description="A PORT SCANNER\n USAGE : python argparse_demo.py ipaddr 1 65535 -v -t 1")
	# POSITIONAL ARGUMENTS
	parser.add_argument("target", help="target ip address", type=str)
	parser.add_argument("start_port", help="port to start scanning from ", type=int)
	parser.add_argument("end_port", help="port to stop scanning", type=int)
	# OPTIONAL ARGUMENTS 
	parser.add_argument("-v", "--verbose", default=False, action="store_true", help="Display more informations to the screen")
	parser.add_argument("-t", "--thread", default=1.0, type=float, help="Amount of time it takes on each operation ")

	args = parser.parse_args()

	if args.start_port < 1 or args.end_port>65535 or args.start_port>args.end_port:
		print("Your port must range between 1 - 65535 (end_port > start_port)")


	print(args)

	# THE ARGUMENTS ARE COMPLETE 
	# PORT SCANNER WITH SOCKET 
	print(f"[-] Starting port scan on Host {args.target}")

	for port in range(args.start_port, args.end_port):
		SOCKET = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		SOCKET.settimeout(args.thread)
		response = SOCKET.connect_ex((args.target, port))

		if args.verbose:
			print(f"[*]Scanning port {port}")

		if response == 0 : 
			print(f"[+]Open port : {port}")
			open_ports.append(port)

	
	if not open_ports:
		print("No Open Ports were Found!!")
	else:
		print("OPEN PORTS ")
		for i in open_ports:
			print("[+] PORT {port}")


	SOCKET.close()

except KeyboardInterrupt:
	print("The Program was Interrupted !!")
