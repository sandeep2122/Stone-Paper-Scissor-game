from get_user import get_user_choice
from get_computer import get_computer_choice
from winner import get_winner
from update_score import update_score
from show_score import show_score

def play_game():
    scores = {"user": 0, "computer": 0, "draw": 0}

    print(" Stone Paper Scissor Game")

    while True:
        user = get_user_choice()

        if user == "exit":
            print("Game Over ")
            show_score(scores)
            break

        if user not in ["stone", "paper", "scissor"]:
            print("Invalid choice! Try again.")
            continue

        comp = get_computer_choice()
        print("Computer chose:", comp)

        result = get_winner(user, comp)

        if result == "Draw":
            print("It's a Draw!")
        elif result == "User":
            print("You Win ")
        else:
            print("Computer Wins ")

        update_score(result, scores)
        show_score(scores)



play_game()