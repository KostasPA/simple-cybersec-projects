import socket

domain = input("Just give me the domain: ")

with open("wordlists.txt", "r") as f:
    words = f.read().splitlines()


for word in words:
    subdomain = f"{word}.{domain}"
    try:
        ip = socket.gethostbyname(subdomain)
        print(f"FOUND: {subdomain} -> {ip}")
    except socket.gaierror:
        pass 