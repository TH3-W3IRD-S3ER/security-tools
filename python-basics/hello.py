name = input("what's your name? ")
port_text = input("what's your favourite port? ")

try:
    port = int(port_text)
except ValueError:
    print("no port like that here!")
    exit()

if port < 1 or port > 65535:
    print("port must be between 1 and 65535")
    exit()

print(f"{name.upper()} likes port {port + 1}")

if port == 21:
    print("That's usually FTP")
elif port == 22:
    print("That's usually SSH")
elif port == 23:
    print("That's usually Telnet")
elif port == 25:
    print("That's usually SMTP (mail)")
elif port == 80:
    print("That's usually HTTP")
elif port == 443:
    print("That's usually HTTPS")
elif port == 3389:
    print("That's usually RDP (Windows remote desktop)")
else:
    print("I don't know that one yet")
