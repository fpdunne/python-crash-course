players = ['charles', 'martina', 'michael', 'florence', 'eli']

print(players[0:3])
# This cant be done directly -> List comprehensions
print([player.title() for player in players[0:3]])
print(players[:4])
print(players[2:])
print(players[-3:])

print()
players = ['charles', 'martina', 'michael', 'florence', 'eli']

print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())
