count = 0

for port in range(20, 31) :
       print(f"checking port {port}")
       if port in (21, 22, 23, 25) :
             print("  -> known service")
             count = count + 1

print(f"known service found: {count}")
