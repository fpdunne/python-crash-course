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

print("Good news! A larger table just cleared out at the restaurant!")
guests.insert(0, 'Ada Lovelace')
guests.insert(2, 'Albert Einstsein')
guests.append('Janis Joplin')

invitation = "Hello, " + guests[0] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[1] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[2] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[3] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[4] + "! Would you like to have dinner with me?"
print(invitation)
invitation = "Hello, " + guests[5] + "! Would you like to have dinner with me?"
print(invitation)
