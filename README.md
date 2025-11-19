# Python Port Scanner

This is a simple Python **port scanner** that checks a target IP address and tells you which ports are open.  
It uses Python’s `socket` module to try connecting to each port in a range and reports the ones that respond.

The script also uses `argparse` so you can run it from the command line and pass arguments like the target IP, start port, end port, timeout, and verbose mode.

---

## What the Script Does

- Takes an IP address and a port range from the command line  
- Tries to connect to each port in the range  
- If the port accepts the connection, it is marked as *open*  
- If `-v` (verbose) is used, it prints every port as it scans  
- Collects all open ports and prints them at the end  
- Handles invalid port ranges  
- Stops safely if you press `CTRL + C`

---

## How It Works (Simple Explanation)

1. You run the script and give it:
   - the IP address you want to scan  
   - the starting port  
   - the ending port  
   - optional flags  
   
2. The program loops through each port one by one.

3. For each port:
   - it creates a socket  
   - the socket tries to connect to the port  
   - if the connection succeeds → the port is open  
   - if not → the port is closed or filtered  

4. At the end, it prints all the open ports it found.

5. If no open ports are found, it tells you.

---

## How to Use It

Run it from your terminal like this:

```bash
python port_scanner.py <ip> <start_port> <end_port>


