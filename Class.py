class Student:
    def __init__(self, username, address):
        self.username = username
        self.address = address

    def greeting(self):
        print("Hello", self.username)

    def show_address(self):
        print("From", self.address)

raminfo = Student("ram", "kathmandu")
raminfo.greeting()
raminfo.show_address()
