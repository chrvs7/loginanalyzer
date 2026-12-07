# list of the login records (username,result)
login_records = [
    "admin,failed",
    "jwilson,success",
    "admin,failed",
    "mgarcia,success",
    "admin,failed",
    "tlee,failed",
    "tlee,failed",
    "admin,failed",
    "jwilson,failed",
    "admin,failed"
]


def analyze_logins():
    # counters
    total = 0
    successful = 0
    failed = 0
    failed_by_user = {}

    # loop through every record
    for record in login_records:
        # split the username and result
        parts = record.split(",")
        username = parts[0]
        result = parts[1]
        total = total + 1

        # check if the login worked or failed
        if result == "success":
            successful = successful + 1
        elif result == "failed":
            failed = failed + 1
            # count failed logins for each user
            if username in failed_by_user:
                failed_by_user[username] = failed_by_user[username] + 1
            else:
                failed_by_user[username] = 1
        else:
            print("Unknown result for", username)

    # percentages
    success_percent = successful / total * 100
    failure_percent = failed / total * 100

    # figure out the risk level
    if failed >= 6:
        risk = "High Risk"
    elif failed >= 3:
        risk = "Concerning"
    else:
        risk = "Normal"

    # print the report
    print("Security Login Report")
    print("Total login attempts:", total)
    print("Successful logins:", successful)
    print("Failed logins:", failed)
    print("Success percentage:", round(success_percent, 1))
    print("Failure percentage:", round(failure_percent, 1))
    print("")
    print("Failed logins by user:")
    # flag users with 3 or more failed logins
    for user in failed_by_user:
        if failed_by_user[user] >= 3:
            print(user, failed_by_user[user], "- requires review")
        else:
            print(user, failed_by_user[user])
    print("")
    print("Overall risk level:", risk)

    # recommendation based on the risk level
    if risk == "High Risk":
        print("Recommendation: lock the accounts that need review, reset passwords, and tell a supervisor.")
    elif risk == "Concerning":
        print("Recommendation: keep an eye on the accounts and check with the users.")
    else:
        print("Recommendation: no action needed.")


# run the program
analyze_logins()
