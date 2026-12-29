# servers = {"web-01": 45, "db-01": 91, "mail-01": 78, "backup-01": 96}

# for name, disk in servers.items():
#     if disk > 80:
#         print(f"ALERT: {name} is at {disk}%")
#     else:
#         print(f"OK: {name} is at {disk}%")



servers = {"web01": 98, "db-01": 100, "mail-01": 50}

for name, disk in servers.items():
    if disk > 80:
        print(f"ALERT: {name} is at {disk}%")
    else:
        print(f"OK: {name} is at {disk}%")