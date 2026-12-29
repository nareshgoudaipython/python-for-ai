"""password = 9933
status = "active" | "Not active "
Activity = "log in " | "log out"

user_password = int(input("paasword : "))
if password == user_password:
    #if status == user_at
    print("your password is correct")
else:
    print("your password is not correct")



user_status = input("enter status:")
user_activity = input("enter your activity")
"""


password = 9933
user_password = int(input("Enter password: "))

if user_password != password:
    print("Your password is not correct")
else:
    print("Your password is correct")
    user_status = input("Enter status (active / not active): ").strip().lower()

    if user_status != "active":
        print("Access denied: your account is not active")
    else:
        user_activity = input("Enter activity (log in / log out): ").strip().lower()

        if user_activity == "log in":
            print("You are logged in")
        elif user_activity == "log out":
            print("You are logged out")
        else:
            print("Invalid activity")



temperature = -5

if temperature < 0:
    print("Snow warning")
else:
    print("snow stopped ")


age = 17
has_permission = True

print("Checking access...")

if age >= 18:
    print("Adult access")
else:
    print("Has no Adult access")

print("Check complete")

