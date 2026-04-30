import socket



#Ask the user for a target (IP or hostname like scanme.nmap.org)

target = input("Give me a target(IP or hostname whatever you adore) ")
# It takes the target hostname which we late gonna need for the ip 

#Ask fot a start port and end port to scan 
start_port = int(input("Start port: ")) #starting port
end_port = int(input("End port:")) # ending port 

print(f"Scanning {start_port} to {end_port}..." ) # giving the message that we start the scanning 
#Loop through every port in that range 

ip = socket.gethostbyname(target) # turning the hostname into an ip that we can use
open_ports = 0 # count variable so we can print how many open ports were found

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((ip, port))
    if result == 0:
        print(f"Port {port}-> OPEN")
        open_ports += 1
    s.close()
print(f"\nScan complete. {open_ports} open ports found")
