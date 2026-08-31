#admins username and password
ADMINS = {"Admin1": "SuperSecret#3521"}
#users username and password
USERS = {"User1": "LessSecret#1"}
#messages to display
MESSAGES = {"you are an admin": "admin", "this is super secret": "admin", "this is less secret": "user", "this is public to users and admins": "user"}

while __name__ == "__main__":
    adminlogin = input("login as an admin or a user?(a for admin, u for user): ")

    #if statement to decide which login dictionary to look into
    if adminlogin == "a":
        try:
            #checking username of admin
            username = input("input username: ")
            if username in ADMINS:
                #checking password of admin
                password = input("input password: ")
                if password == ADMINS[username]:
                    #if both are correct it displays the message
                    for key in MESSAGES:
                        if MESSAGES[key] == "admin" or MESSAGES[key] == "user":
                            print(str(key))
                        else:
                            continue
                else:
                    #exception raised if password doesn't match
                    print("password doesn't match username.")
                    raise Exception
            else:
                #exception raised if username doesn't match
                print("admin not found.")
                raise Exception
        except:
            continue
    elif adminlogin == "u":
        try:
            #checking username of user
            username = input("input username: ")
            if username in USERS:
                #checking password of user
                password = input("input password: ")
                if password == USERS[username]:
                    #if both are correct it displays the message
                    for key in MESSAGES:
                        if MESSAGES[key] == "user":
                            print(str(key))
                        else:
                            continue
                else:
                    #exception raised if password doesn't match
                    print("password doesn't match username.")
                    raise Exception
            else:
                #exception raised if username doesn't match
                print("user not found.")
                raise Exception
        except:
            continue
    else:
        #reprompts if incorrect input is entered
        print("Please only input either 'a' or 'u'.")