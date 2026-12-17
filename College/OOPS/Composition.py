# Component class
class Engine:

    def start(self):
        print("Engine started")


# Main class
class Car:

    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        print("Car is starting...")
        self.engine.start()
        print("Car is ready!")


# Creating object
c = Car()

# Calling method
c.start_car()