#admins username and password
ADMINS = {"Admin1": "SuperSecret#3521"}
#users username and password
USERS = {"User1": "LessSecret#1"}
#messages to display
MESSAGES = {"you are an admin": "admin", "this is super secret": "admin", "this is less secret": "user", "this is public to users and admins": "user"}

while __name__ == "__main__":
    adminlogin = input("login as an admin or a user?(a for admin, u for user): ")
    
    if adminlogin == "a":
        try:
            username = input("input username: ")
            if username in ADMINS:
                password = input("input password: ")
                if password == ADMINS[username]:
                    for key in MESSAGES:
                        if MESSAGES[key] == "admin" or MESSAGES[key] == "user":
                            print(str(key))
                        else:
                            continue
                else:
                    print("password doesn't match username.")
                    raise Exception
            else:
                print("admin not found.")
                raise Exception
        except:
            continue
    elif adminlogin == "u":
        try:
            username = input("input username: ")
            if username in USERS:
                password = input("input password: ")
                if password == USERS[username]:
                    for key in MESSAGES:
                        if MESSAGES[key] == "user":
                            print(str(key))
                        else:
                            continue
                else:
                    print("password doesn't match username.")
                    raise Exception
            else:
                print("user not found.")
                raise Exception
        except:
            continue