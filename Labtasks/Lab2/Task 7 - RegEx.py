from re import split

print(split(r'\W+', 'Words, words , Words'))
print(split(r'\W+', "Word's words Words"))
print(split(r'\W+', 'On 12th Jan 2016, at 11:02 AM', 1))
print(split(r'\W+', 'On 12th Jan 2016, at 11:02 AM'))
print(split(r'\d+', 'On 12th Jan 2016, at 11:02 AM'))