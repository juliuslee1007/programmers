def complete(logs):
    completed_user = {}

    for one in logs:
        user, endpoint, status_code = one.split()
        if status_code == "200":
            completed_user.setdefault(user, set()).add(endpoint)

    result = {}

    for user, endpoint in completed_user.items():
        if len(endpoint) >= 2:
            result[user] = endpoint
    return result
print(complete([ "u1 /home 200", "u1 /login 500", "u2 /home 200", "u2 /login 300"]))
