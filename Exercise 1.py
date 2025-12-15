class User:
    def __init__(self, username, email):
        self.username= username
        self.email= email
    
    def display_user(self):
        print("Username: ", self.username)
        print("Email:", self.email)

user1= User("Aabhash", "aabhashshahi@gmail.com")
user1.display_user()