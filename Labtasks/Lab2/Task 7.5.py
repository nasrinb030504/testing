import re

match = re.sub(r"\d", "#", "hello 1234 my password is 93754895748")
print(match)