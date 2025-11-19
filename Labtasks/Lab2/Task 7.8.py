import re

string = "I am running walking and talking"
regex = r"\b[A-Za-z]+ing$\b"
match = re.findall(regex, string)
print(match)