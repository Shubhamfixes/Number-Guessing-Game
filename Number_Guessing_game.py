import random
import time
from colorama import Fore, init

init(autoreset=True)

print(Fore.BLUE + """
******************************************************

            NUMBER GUESSING GAME 🎮

******************************************************
""")

name = input("Enter your name: ")

print(Fore.GREEN + f"\nWelcome {name}....")
print("Loading Game...")
time.sleep(1)

score = 0
best_score = 0
games_played = 0

while True:

    games_played += 1

    print(Fore.YELLOW + """
Choose Difficulty Level

1. Easy   (1 - 50)
2. Medium (1 - 200)
3. Hard   (1 - 400)
""")

    choice = input("Select Difficulty: ")

    if choice == "1":

        limit = 50
        attempts_left = 15

    elif choice == "2":

        limit = 200
        attempts_left = 10

    elif choice == "3":

        limit = 400
        attempts_left = 7

    else:

        print(Fore.RED + "Invalid Difficulty...")
        continue


    computer = random.randint(1, limit)

    print(Fore.GREEN + f"\nGuess the number between 1 to {limit}")
    print(Fore.MAGENTA + f"Attempts Left: {attempts_left}\n")


    while attempts_left > 0:

        try:

            guess = int(input("Enter guess number...: "))

            # Secret Cheat Code 😄
            if guess == 999:

                print(Fore.CYAN + f"Cheat Code Activated... number was {computer}")
                continue


            attempts_left -= 1


            if guess > computer:

                print(Fore.RED + "Too High...^^")


            elif guess < computer:

                print(Fore.CYAN + "Too Low..˅˅")


            else:

                print(Fore.LIGHTGREEN_EX + "\nCorrect Guess...")

                points = attempts_left * 10

                score += points

                if score > best_score:

                    best_score = score

                print(Fore.GREEN + f"You earned {points} points")
                print(Fore.YELLOW + f"Total Score: {score}")

                if attempts_left >= 10:

                    print(Fore.CYAN + "Legendary Player...")

                elif attempts_left >= 5:

                    print(Fore.GREEN + "Good Job..")

                else:

                    print(Fore.YELLOW + "That was so close...")

                break


            # Close Hint System...

            if abs(guess - computer) <= 10:

                print(Fore.YELLOW + "Vry Close..")


            print(Fore.MAGENTA + f"Attempts Left: {attempts_left}\n")


        except ValueError:

            print(Fore.RED + "Pleasee... enter numbers only...")


    else:

        print(Fore.RED + "\nGAME OVER...")
        print(Fore.YELLOW + f"The correct number was {computer}")
        print(Fore.CYAN + f"Total Score: {score}\n")


    print(Fore.BLUE + f"\nGames Played: {games_played}")
    print(Fore.GREEN + f"Best Score: {best_score}\n")


    play_again = input("Do you want to play again? (yes/no): ").lower()


    if play_again != "yes":

        print(Fore.LIGHTGREEN_EX + f"\nThanks for Playing.... {name} ")
        print(Fore.CYAN + f"Final Score: {score}")

        break