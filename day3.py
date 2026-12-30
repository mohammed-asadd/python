failed_logins = ["admin", "john", "admin", "sara", "admin", "john"]

counts = {}

for user in failed_logins:
    if user in counts:
        counts[user] += 1
    else:
        counts[user] = 1

print(counts)

for user, total in counts.items():
    if total >= 3:
        print(f"ALERT: {user} failed login {total} times")
    else:
        print(f"OK: {user} failed login {total} times")