import math

radius = float(input("Enter radius in : "))
height = float(input("Enter height: "))

surface_area = (math.pi * radius * radius * 2 ) + (2 * math.pi * radius * height)
print(f"The surface area of a cylinder with radius {radius} and height {height} is {surface_area:.2f}.")