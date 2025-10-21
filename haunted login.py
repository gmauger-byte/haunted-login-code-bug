
#persistent credentials store (simulated)
credentials = {
    "ghost": "boo123",
    "witch": "Spellbound",
    "zombie": "brains!"
}

def haunted_login(username, password):
    #moved outside main function credentials = {
    #    "ghost": "boo123",
    #    "witch": "Spellbound",
    #    "zombie": "brains!"
    #}
    if username in credentials: 
        if credentials[username] == password:
            print(f"Welcome back to the grave, {username}!")
        else:
            print("Incorrect password. Try again... if you dare.")
    else:
        print("User not found. Summoning new account...")

haunted_login("ghost", "boo123")
haunted_login("vampire", "fangs!")
haunted_login("witch", "Spellbound")

    