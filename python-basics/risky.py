try:
    port = int(input("Enter a port number: "))
except ValueError:
    print("That is not a number.")
    exit()

if port in (21, 23, 3389):
    print("Risky: often attacked")
elif port in (22, 80, 443):
    print("Common service")
else:
    print("Unknown")

