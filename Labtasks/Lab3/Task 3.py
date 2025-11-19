import math

print("I can evaluate functions of x where \n f(x) = cos(2x) \n f'(x) = -2sin(2x) \n and f''(x)=-4cos(2x). \n Pretty neat right? go ahead and insert a value for x!\n" )

x = float(input("What is your value for x?"))

function_of_x = math.cos(2*x)
first_derivative = -2 * math.sin(2 * x)
second_derivative = -4 * math.cos(2 * x)

print(f"f(x) = {function_of_x:.2f} \n first_derivative = {first_derivative:.2f} \n second_derivative = {second_derivative:.2f}")