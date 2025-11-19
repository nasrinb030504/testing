results = []

for number in range(1999,4001):
    if (number % 9 == 0) and (number % 2 != 0):
        results.append(str(number))


print (",".join(results))

#something
