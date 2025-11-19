import re

match = re.findall(r"^a\w*e$", "apple hello elephant ate")
print(match)
