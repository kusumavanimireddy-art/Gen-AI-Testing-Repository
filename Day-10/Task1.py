#test login api, create custom exception for  each of these
#rules:
#1.username cannot be empty
# password cannot be empty
# username should be admin
# password should be admin@123

#test case design:
#tc001|admin|admin@123|login successfully
#tc002|empty|admin@123|username shoudnt be empty
#tc003|admin|empty|password shoudnt be empty

class EmptyUsernameError(Exception):
    pass

class EmptyPasswordError(Exception):
    pass

class InvalidUsernameError(Exception):
    pass

class InvalidPasswordError(Exception):
    pass



def login(username, password):

    if username == "":
        raise EmptyUsernameError("Username shouldn't be empty")

    if password == "":
        raise EmptyPasswordError("Password shouldn't be empty")

    if username != "admin":
        raise InvalidUsernameError("Invalid username")

    if password != "admin@123":
        raise InvalidPasswordError("Invalid password")

    print("Login successfully")


# TC001
username = input("Enter username: ")
password = input("Enter password: ")

try:
    login(username, password)

except Exception as e:
    print(e)