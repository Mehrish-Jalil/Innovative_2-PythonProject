import random

def aiza_game():
    play_again = "y"

    while play_again.lower() == "y":
        secret = random.randint(1, 50)
        attempts = 0

        print("\nI have selected a number between 1 and 50.")
        print("Try to guess it!")

        while True:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess > secret:
                print("Too HIGH! Try again.")
            elif guess < secret:
                print("Too LOW! Try again.")
            else:
                print(f"Correct! You guessed it in {attempts} attempts.")
                break
        
        play_again = input("Do you want to play again? (y/n): ")

    print("\nThanks for playing!")

# Run the game
aiza_game()
