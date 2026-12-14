guests = ['Tom Waits', 'Axel Rose', 'Finley Peter Dunne']

invitation = "Hello, " + guests[0] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[1] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[2] + "! Would you like to have dinner with me?"
print(invitation)

print("Unfortunatly " + guests[0] + " is busy and cant make it.")

guests[0] = 'Slash'

invitation = "Hello, " + guests[0] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[1] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[2] + "! Would you like to have dinner with me?"
print(invitation)

print("A problem just came up! Im a bit short on cash. I can only invite two of you! Sorry!")

print(guests)

print("Sorry " + guests[-1] + "! Maybe next time, ok?")
guests.pop()
print(len(guests))
print(guests)

invitation = "Hello, " + guests[0] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[1] + "! Would you like to have dinner with me?"
print(invitation)

print(guests[0] + " and " + guests[1] + ": you guys are still invited!")

del guests[0]
del guests[0]
print(guests)
