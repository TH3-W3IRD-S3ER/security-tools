ports = [22, 80, 443, 3306, 21]

with open("ports.txt", "w") as f :
        for p in ports :
               if p < 100 :
                     f.write(f"port {p}\n")
print("saved")
