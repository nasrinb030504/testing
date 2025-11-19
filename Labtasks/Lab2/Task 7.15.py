import re

string = "50% of 100 is 50"
regex = r"\d+(?=%)"

print(re.findall(regex, string))