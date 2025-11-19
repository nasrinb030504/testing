import math
y = input("Enter a number: ")
y = y.split(",")

numbers_list = []

for numbers in y:
    cleaned_number = numbers.strip()
    converted_number = int(cleaned_number)
    numbers_list.append(converted_number)

for numbers in numbers_list:
    R = round(math.sqrt((3*70*numbers)/25))
    print(R)