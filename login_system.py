# Simple Login System in Python
# Author: Akansha Mishra

# Stored credentials
stored_username = "admin"
stored_password = "1234"

# Taking input from user
username = input("Enter username: ")
password = input("Enter password: ")

# Authentication check
if username == stored_username and password == stored_password:
    print("Login successful! Welcome,", username)
else:
    print("Invalid username or password")
