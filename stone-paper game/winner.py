def get_winner(user, comp):
    if user == comp:
        return "Draw"
    elif (user == "stone" and comp == "scissor") or \
         (user == "paper" and comp == "stone") or \
         (user == "scissor" and comp == "paper"):
        return "User"
    else:
        return "Computer"