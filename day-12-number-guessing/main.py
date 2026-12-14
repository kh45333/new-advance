import random

print("Welcome to Number Guessing Game")
print("im thinking of a number between 1 and 100")
difficult = input("choose a difficulty. Type 'easy' or hard': ").lower()
if difficult == "easy":
    attempt_1 = 10
elif difficult == "hard":
    attempt_1 = 5
else:
    attempt_1 = 6

def main(attempt):
    random_number = random.randint(1, 100)
    aesthetic_number = 0
    while attempt > 0 or attempt != 0:
        aesthetic_number = aesthetic_number + 1
        try_opportunity = int(input(f"{aesthetic_number}. Guess the number: "))
        if random_number == try_opportunity:
            print("You guessed the number!")
            attempt = 0

        else:
            if try_opportunity > random_number:
                print("too high")
            else:
                print("too low")
            attempt -= 1

main(attempt_1)
