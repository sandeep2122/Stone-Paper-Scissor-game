def update_score(result, scores):
    if result == "User":
        scores["user"] += 1
    elif result == "Computer":
        scores["computer"] += 1
    else:
        scores["draw"] += 1
        