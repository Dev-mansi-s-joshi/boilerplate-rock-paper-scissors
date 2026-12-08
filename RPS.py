def player(prev_play, opponent_history=[], play_order={}):
    if not prev_play:
        prev_play = 'R'

    opponent_history.append(prev_play)
    prediction = 'P'

    n = 5
    if len(opponent_history) > n:
        pattern = "".join(opponent_history[-n:])
        seq = "".join(opponent_history[-(n + 1):])
        play_order[seq] = play_order.get(seq, 0) + 1

        possible = [pattern + "R", pattern + "P", pattern + "S"]
        predict = max(possible, key=lambda key: play_order.get(key, 0))

        if predict[-1] == "P":
            prediction = "S"
        elif predict[-1] == "R":
            prediction = "P"
        elif predict[-1] == "S":
            prediction = "R"

    return prediction
