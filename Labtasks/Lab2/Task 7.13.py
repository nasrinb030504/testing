import re

match = re.findall(r"([#@][A-Za-z]\w+\b)" , "Loving #Python and following @OpenAI!" )

print(match)