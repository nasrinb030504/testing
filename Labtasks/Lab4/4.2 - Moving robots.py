class Robot1:
    def __init__(self):
        """Initialises the robot"""
        self.batteryCharge = 5.0
        self.distance= 0

    def move(self, distance):
        """Moves the robot"""

        energy_needed = 0.5 * distance

        if self.batteryCharge >= energy_needed:
            for unit in range(0, int(distance) + 1, 10):
                print({unit}, end="-->")
            print()

            self.distance += distance
            self.batteryCharge -= energy_needed

            print(f"Distance travelled: {distance}")
            print(f"Battery Charge: {self.batteryCharge}")
            if self.batteryCharge <= 3:
                print("Your battery is running low! You may want to recharge!")
        else:
            print("Battery charge too low!")


    def batteryReCharge(self, charge):
        self.batteryCharge += charge
        print(f"Battery Recharge: {self.batteryCharge}")

    def selfInfo(self):
        print(f"The current battery charge is {self.batteryCharge}")
        print(f"The total distance travelled is: {self.distance}")


class Robot2:
    def __init__(self, name):
        """Initialises the robot"""
        super().__init__()
        self.sayings = []
        self.name = name

    def setSayings(self, sayings_list):
        self.sayings = sayings_list

    def speak(self):
        for s in self.sayings:
            print(f"{self.name} says {s}")



Shadow = Robot2("Shadow")
Shadow.setSayings(["Meow"])
Shadow.speak()