import random


def play():
    secret = random.randint(1, 20)
    attempts = 0
    while True:
        try:
            guess = int(input("Guess a number from 1 to 20: "))
        except ValueError:
            print("Enter a whole number.")
            continue
        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print("Correct in %d attempts!" % attempts)
            break


if __name__ == "__main__":
    play()
