ports = [21, 22, 23, 25, 80, 443, 3389, 8080]

risky = [21, 23, 3389]

count = 0

for port in ports :
        print(f"checking port {port}")
        if port in risky :
            print(" -> risky!")
            count = count + 1

print(f" risky found: {count}")
