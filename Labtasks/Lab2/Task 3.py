from operator import itemgetter

players = [
    ("John", 20, 60),
    ("Anna", 20, 70),
    ("Json", 23, 120)
]

sorted_players = sorted(players,  key=itemgetter(0,1,2))

print(sorted_players)