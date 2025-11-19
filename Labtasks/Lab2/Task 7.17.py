import re

print(re.findall(r"(?<=\$)\d+", "Price is $50, discount $5"))