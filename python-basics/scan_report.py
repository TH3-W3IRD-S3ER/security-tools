servers = [
    {"ip": "192.168.1.5", "port": 22, "status": "open"},
    {"ip": "192.168.1.5", "port": 80, "status": "closed"},
    {"ip": "192.168.1.9", "port": 443, "status": "open"},
    {"ip": "192.168.1.9", "port": 3306, "status": "open"},
]
open_count = 0

for server in servers:
                      print(f"Server {server['ip']} has port {server['port']} {server['status']}")
                      if server["status"] == "open":
                           open_count = open_count + 1
                      if server["port"] == 3306:
                                         print(f"Warning: database port open on {server['ip']}")

print(f"open ports: {open_count}")
