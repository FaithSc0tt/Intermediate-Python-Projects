import random


def roll():
    min_value = 1
    max_value = 6
    roll_result = random.randint(min_value, max_value)

    return roll_result


while True:
    players = input("Enter the number of players (2-4): ")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Invalid input. Please enter a number between 2 and 4.")
    else:
        print("Invalid input. Please enter a number between 2 and 4.")

max_score = 50
player_scores = [0 for _ in range(players)]

while max(player_scores) < max_score:

    for player_idx in range(players):
        print("\nPlayer number", player_idx + 1, "turn has just started!")
        print("Your current score is: ", player_scores[player_idx], "\n")
        current_score = player_scores[player_idx]

        while True:
            should_roll = input("Would you like to roll? (y): ").lower()
            if should_roll != 'y':
                break

            roll_result = roll()
            if roll_result == 1:
                print("You rolled a 1! Turn done!")
                break
            else:
                print(f"You rolled a {roll_result}.")
                current_score += roll_result
                if current_score >= max_score:
                    break

            print(f"Your current score is {current_score}.")

        player_scores[player_idx] = current_score
        print("Your total score is: ", player_scores[player_idx])

        if player_scores[player_idx] >= max_score:
            break

winner_score = max(player_scores)
winner_idx = player_scores.index(winner_score)
print("Player number", winner_idx + 1, "is the winner with a score of", winner_score)
