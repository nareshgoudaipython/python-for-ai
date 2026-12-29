password = 9933

user_password = int(input("enter your Password : "))
if password == user_password:
    print("You have the access")
else :
    print(" you don't have the access")




# 1. ATM access
password = input("Enter password: ")
if password == "1234":
    print("Access granted")
else:
    print("Wrong password")

# 2. Weather app
temperature = -5
if temperature < 0:
    print("Snow warning")

# 3. Game
health = 0
if health <= 0:
    print("Game Over")

# 4. Button click
clicked = input("Click the button? (yes/no): ")
if clicked == "yes":
    print("Action performed")