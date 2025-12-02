import random

def get_rounds():
    """
    Prompts the user for the number of rounds to play and validates the input.
    """
    while True:
        try:
            rounds = int(input("How many rounds would you like to play? "))
            if rounds > 0:
                return rounds
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_player_choice():
    """
    Prompts the player for their choice and validates the input.
    """
    while True:
        player_choice = input("Enter your choice (rock, paper, or scissors): ").lower()
        if player_choice in ['rock', 'paper', 'scissors']:
            return player_choice
        else:
            print("Invalid choice. Please choose rock, paper, or scissors.")

def play_game(rounds):
    """
    Plays the rock, paper, scissors game for a specified number of rounds.
    """
    player_wins = 0
    computer_wins = 0
    choices = ['rock', 'paper', 'scissors']

    print(f"\nLet's play a game of {rounds} rounds!")

    for i in range(1, rounds + 1):
        print(f"\n--- Round {i} ---")
        player_choice = get_player_choice()
        computer_choice = random.choice(choices)
        print(f"You chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")

        if player_choice == computer_choice:
            print("It's a tie!")
        elif (player_choice == 'rock' and computer_choice == 'scissors') or \
             (player_choice == 'paper' and computer_choice == 'rock') or \
             (player_choice == 'scissors' and computer_choice == 'paper'):
            print("You win this round!")
            player_wins += 1
        else:
            print("Computer wins this round!")
            computer_wins += 1

        print(f"Score: You {player_wins} - {computer_wins} Computer")

    print("\n*** GAME OVER ***")
    if player_wins > computer_wins:
        print("🎉 Congratulations! You are the overall winner! 🎉")
    elif computer_wins > player_wins:
        print("💻 The computer is the overall winner. Better luck next time! 💻")
    else:
        print("🤝 The game is a tie! 🤝")

def play_again():
    """
    Prompts the player whether to play another game.
    """
    while True:
        answer = input("Do you want to play again? (yes/no): ").lower()
        if answer in ['yes', 'y']:
            return True
        elif answer in ['no', 'n']:
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

# Main game loop
if __name__ == "__main__":
    while True:
        num_rounds = get_rounds()
        play_game(num_rounds)
        if not play_again():
            print("\nThanks for playing! Goodbye.")
            break
