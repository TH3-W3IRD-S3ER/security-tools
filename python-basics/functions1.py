def check_port(port) :
               print(f"checking port {port} ....")
check_port(22)
check_port(80)
check_port(443)

def is_risky(port) :
              if port == 3306 or port == 6379 :
                       return True
              return False
print(is_risky(22))
print(is_risky(3306))
print(is_risky(6379))


ports = [22, 80, 443, 3306, 6379]

for p in ports :
       if is_risky(p) :
           print(f"port {p}  is risky, report it")
       else :
              print(f"port {p} is fine")
