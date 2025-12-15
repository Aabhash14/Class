class Login:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login_check(self):
        if self.username == "qa_user" and self.password == "qa123":
            print ("Login Passed")
        
        else:
            print ("Login Failed")

# login1 = Login("qa_user", "qa123")
# login1.login_check()

# login2 = Login("admin", "4321")
# login2.login_check()

username = input("Enter username: ")
password = input("Enter password: ")

login3 = Login(username, password)
login3.login_check()