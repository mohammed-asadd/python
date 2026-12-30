logs = [
    "ERROR web-01 timeout",
    "INFO db-01 started",
    "ERROR mail-01 disk-full",
    "INFO web-01 restarted"
]

errors = 0

for line in logs:
    parts = line.split()
    level = parts[0]
    server = parts[1]
    message = parts[2]

    if level == "ERROR":
        errors =+ 1
        print(f"{server} has a problem: {message}")

print(f"Total errors: {errors}")