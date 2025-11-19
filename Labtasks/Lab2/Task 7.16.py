import re

print(re.findall(r"(\b\w+\b(?!,))" , "red, blue, green yellow"))