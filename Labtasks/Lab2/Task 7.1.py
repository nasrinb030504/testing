import re

string = "My cat eats fish 24/7"
regex = r"[A-Za-z]+"
match = re.findall(regex, string)
print(match)