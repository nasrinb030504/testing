import re

String = "Room 12 costs 200 dollars"
regex = r"\d+"
match = re.findall(regex, String)
print(match)