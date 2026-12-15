#validate user inputs
#1.username is no more than 12 characters.
# username must not contain any spaces
#Username must not contain any digits.
username = input ("enter a username: ")
if len(username) > 12 :
    print("Now more than 12 characters is allowed.")
elif not username.find(" ") == -1:
    print("No spaces should be included in a username.")
elif not  username.isalpha():
    print("Username should not contain any digits.")
else :
    print(f"Welcome.{username}")

