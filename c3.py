# Robot Introduction Program
# Object-Oriented Programming - 1

# Define the Robot class
class Robot:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Hello, my name is {self.name}! I am a friendly robot.")

# Create robot objects
robot1 = Robot("Tom")
robot2 = Robot("Jerry")

# Make them introduce themselves
robot1.introduce()
robot2.introduce()
