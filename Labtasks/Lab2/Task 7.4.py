import re

string = "Bob based bread besides Bill"
regex = r".b[a-z]+"
match = re.findall(regex, string)
print(match)