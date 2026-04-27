# Step 2: Users
users = {
    "Blessy": "1234",
    "John": "abcd"
}

# Step 3: Function
def login(username, password):
    if username in users:
        if users[username] == password:
            print("Login Successful")
        else:
            print("Wrong Password")
    else:
        print("User not found")

# Step 4: Input
username = input("Enter username: ")
password = input("Enter password: ")

# Step 5: Call function
login(username, password)