# services = {"nginx": "running", "mysql": "stopped", "redis": "running", "backup": "stopped"}

# stopped = []

# for name, state in services.items():
#     if state == "stopped":
#         stopped.append(name)

# print(f"{len(stopped)} of {len(services)} services are stopped")

# for name in stopped:
#     print(f"Restart needed: {name}")


moreservices = {"db-01": 90, "web-01": 80, "mail-01": 30}

needsAttention = []

for name, disk in moreservices.items():
    if disk > 50:
        needsAttention.append(name)

print(f"{len(moreservices)} of {len(needsAttention)} services needs attention!")

for name in needsAttention:
    print(f"Attention needed: {name}")

