# def check_disk(disk):
#     if disk >= 90:
#         return "CRITICAL"
#     elif disk >= 80:
#         return "WARNING"
#     else:
#         return "OK"

# servers = {"web-01": 90, "db-01": 83, "mail-01": 67}

# for name, disk in servers.items():
#     status = check_disk(disk)
#     print(f"{name}: {disk}% - {status}")


def disk_check(disk):
    if disk >= 90:
        return "CRITICAL"
    elif disk >= 80:
        return "WARNING"
    else:
        return "OK"

servers = {"web-01": 95, "db-01": 83, "mail-01": 45}

for name, disk in servers.items():
    status = disk_check(disk)
    print(f"{name}: {disk}% - {status}")