#a ChainMap lets you combine multiple dictionaries (or mappings) and treat them as one big dictionary when you search for keys.
from collections import Counter

word_counter = Counter()
words = ['rome', 'rome', 'paris', 'venice', 'venice', 'venice']
for word in words:
    word_counter[word] += 1

for word in words:
    word_counter[word] += 1

print(word_counter)

