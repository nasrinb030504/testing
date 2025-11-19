import re

match = re.findall(r"[A-Za-z0-9.%-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}", 'test@mail.com user.name@domain.org')
print(match)