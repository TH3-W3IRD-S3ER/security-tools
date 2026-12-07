def port_name(port) :
       if port == 22 :
             return "ssh"
       elif port == 80 :
             return "http"
       elif port == 443 :
               return "https"
       else :
         return "unknown"

ports = [22, 80, 443, 8080]

for p in ports :
      name = port_name(p)
      print(f"Port {p} is probably {name}")
