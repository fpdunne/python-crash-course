magicians = ['alice', 'david', 'carolina']

for magician in magicians:
    print(magician)

print()
for magician in magicians:
    print(magician.title() + ", that was a great trick!")

print()
for magician in magicians:
    print(magician.title() + ", that was a great trick!")
    print("I can\'t wait to see your next trick, " + magician.title() + ".\n")

print()
for magician in magicians:
    print(magician.title() + ", that was a great trick!")
    print("I can\'t wait to see your next trick, " + magician.title() + ".\n")
print("Thank you, everyone. That was a great magic show!")  # There should be a new line for readability
# If this was supposed to be inside the loop the result won't be the expected one

# print()
# for magician in magicians:
print(magician.title() + ", that was a great trick!")
# Indentation error
