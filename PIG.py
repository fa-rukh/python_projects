import random
import sys


def roll():
    return random.randint(1, 8)


# Player input
while True:
    players = input("Enter number of players (2 - 6): ")

    if players.lower() == "q":
        sys.exit("Game exited.")

    if players.isdigit():
        players = int(players)
        if 2 <= players <= 6:
            break
        else:
            print("Must be between 2 and 6 players.")
    else:
        print("Invalid input, try again.")


max_score = 50
player_scores = [0 for _ in range(players)]


# Main game loop
while max(player_scores) < max_score:

    for player_idx in range(players):

        print("\nplayer", player_idx + 1, "turn has just started! ")
        print("Total score:", player_scores[player_idx])

        current_score = 0

        while True:
            should_roll = input("would you like to roll (y)? ").lower()
            if should_roll == "q":
                sys.exit("Game exited.")

            if should_roll != "y":
                break

            value = roll()

            if value == 1:
                print("You rolled a 1! Turn over.")
                current_score = 0
                break
            else:
                current_score += value
                print("You rolled:", value)
                print("Current turn score:", current_score)

        player_scores[player_idx] += current_score
        print("Total score:", player_scores[player_idx])

# Winner
winning_score = max(player_scores)
winning_idx = player_scores.index(winning_score)
print(f"\nPlayer {winning_idx + 1} wins with score: {winning_score}")