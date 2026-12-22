answer = 17
attempts = 3

while attempts > 0:
    guess = int(input("Guess a number: "))

    if guess != answer:
        attempts -= 1
        print("Wrong! Try again.")

        if attempts == 1:
            print(str(attempts) + " attempt left")
        else:
            print(str(attempts) + " attempts left")
    else:
        print("Correct!")
        break

if attempts == 0 and guess != answer:
    print("Game over!")
