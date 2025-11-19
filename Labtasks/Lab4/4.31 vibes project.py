class Robot:
    def __init__(self, robot_name, robot_sayings):
        self.name = robot_name
        self.sayings = robot_sayings
        print("The member has been initialised!")
        print(f"Hi, my name is {self.name} and my job is being: {self.sayings}")


print("Welcome to ISoc")

name = input("What is your name? ")
sayings = input("What is your job? ")

robot_sayings = sayings

r1 = Robot(name, sayings)