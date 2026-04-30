from collections import Counter

filepath = input("Just give me the file path ")

threshold = int(input("Flag IPs with more than X requests: "))

ip_counts = Counter()

with open(filepath, "r") as f:
    for line in f:
        ip = line.split()[0] #first word is always the IP
        ip_counts[ip] += 1

for ip, count in ip_counts.most_common():
    if count > threshold:
        print(f"SUSPICIOUS: {ip} -> {count} requests")
print("Analysis complete !!! ")

