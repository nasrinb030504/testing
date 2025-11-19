import re

string = "John Smith Mary Ann Alex Turner"
regex = r"([A-Z][a-z]+\s[A-Z][a-z]+)"
match = re.findall(regex, string)
print(match)