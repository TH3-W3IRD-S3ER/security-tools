with open("results.txt", "a") as f :
        f.write("port 22 is open\n")
        f.write("port 80 is closed\n")

with open("results.txt", "r") as f :
        for line in f :
              print(line.strip())
