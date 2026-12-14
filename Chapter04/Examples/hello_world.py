message = "Hello Python world!"
    # print(message)    # Indentation error

magicians = ['alice', 'david', 'carolina']
for magician in magicians:
    print(magician.title() + ", that was a great trick!")
    print("I can\'t wait to see your next trick, " + magician.title() + ".\n")

    print("Thank you everyone, that was a great m,agic show!")
    # This code will be repeated in the loop becaue of the indentation. The new line does not prevent that

print()
magicians = ['alice', 'david', 'carolina']
# for magician in magicians
    # print(magician)
    # No : this will cause an error
