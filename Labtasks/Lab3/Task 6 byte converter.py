import math

units = ("B", "KB", "MB", "GB")

user_input = int(input("Please enter a number of bytes you would like to convert: "))

def convert_byte(user_input):
    print(f"Byte: {user_input}")
    kilobyte = user_input // 1024
    megabyte = user_input // 1024 // 1024
    gigabyte = user_input // 1024 // 1024 //1024
    print(f"Kilobyte: {kilobyte}")
    print(f"Megabyte: {megabyte}")
    print(f"Gigabyte: {gigabyte}")

convert_byte(user_input)