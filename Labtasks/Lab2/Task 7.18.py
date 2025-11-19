import re

print(re.findall(r"(?<=\b[Tt]he\s)\w+" , "The cat chased the mouse and the dog barked"))