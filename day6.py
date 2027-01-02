# servers = ["db-01", "web-01", "mail-01"]

# with open("servers.txt", "w") as file:
#     for server in servers:
#         file.write(server + "\n")

# with open("servers.txt", "r") as file:
#     for line in file:
#         name = line.strip()
#         print(f"Checking {name}")

servers = ["web-01", "db-01", "mail-01"]

with open("servers.txt", "w") as file:
    for server in servers:
        file.write(server + "\n")

with open("servers.txt", "r") as file:
    for line in file:
        name = line.strip()
        print(f"Checking: {name}")