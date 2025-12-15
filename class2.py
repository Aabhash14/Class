class Car:
    def __init__(self, carname):
        self.carname = carname

    def start(self):
            print(f"{self.carname} will start now")

    def stop(self):
            print(f"{self.carname} will stop now")

byd=Car("BYD")
byd.start()
      