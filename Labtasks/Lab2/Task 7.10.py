import re

string = "coffee canteen dog"
regex = r"\b\w*(\w)\1\w*\b"
match = re.findall(regex, string)
print(match)