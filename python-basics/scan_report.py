servers = [
    {"ip": "192.168.1.5", "port": 22, "status": "open"},
    {"ip": "192.168.1.5", "port": 80, "status": "closed"},
    {"ip": "192.168.1.9", "port": 443, "status": "open"},
    {"ip": "192.168.1.9", "port": 3306, "status": "open"},
]

open_count = 0

with open("report.txt", "w") as f:                      # NEW 1: open the file
    for server in servers:
        line = f"Server {server['ip']} has port {server['port']} {server['status']}"
        print(line)
        f.write(line + "\n")                            # NEW 2: save the line
        if server["status"] == "open":
            open_count = open_count + 1
    f.write(f"Open ports: {open_count}\n")              # NEW 3: save the total

print(f"Open ports: {open_count}")
