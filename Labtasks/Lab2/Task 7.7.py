import re
string = "This test will be pasfrd soon"
regex = r"\b[A-Za-z]{4}\b"
match = re.findall(regex, string)
print(match)