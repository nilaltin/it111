import random

def is_valid_roll(roll):
    return isinstance(roll, int) and 2 <= roll <= 12

def get_roll(user_roll=None):
    if user_roll is None or str(user_roll).strip() == "":
        return random.randint(2, 12), ""

    try:
        roll = int(user_roll)
    except ValueError:
        return None, "Error: Roll must be a whole number between 2 and 12."

    if not is_valid_roll(roll):
        return None, "Error: Roll must be between 2 and 12."

    return roll, ""

def start_new_game():
    return {
        "turn": 1,
        "point": None,
        "finished": False,
        "result": "",
        "last_roll": None,
        "error": ""
    }

def play_turn(state, roll):
    state["last_roll"] = roll
    state["error"] = ""

    if state["finished"]:
        return state

    if not is_valid_roll(roll):
        state["error"] = "Error: Roll must be between 2 and 12."
        return state

    turn = state["turn"]
    point = state["point"]

    if turn == 1:
        if roll in (2, 3, 12):
            state["finished"] = True
            state["result"] = f"Turn {turn}: You rolled {roll}. You lose!"
        elif roll in (7, 11):
            state["finished"] = True
            state["result"] = f"Turn {turn}: You rolled {roll}. You win!"
        else:
            state["point"] = roll
            state["turn"] += 1
            state["result"] = f"Turn {turn}: You rolled {roll}. Point is now {roll}. Continue!"
        return state

    if roll == 7:
        state["finished"] = True
        state["result"] = f"Turn {turn}: You rolled {roll}. You lose!"
    elif roll == point:
        state["finished"] = True
        state["result"] = f"Turn {turn}: You rolled {roll} (your point). You win!"
    else:
        state["turn"] += 1
        state["result"] = f"Turn {turn}: You rolled {roll}. No win/lose yet. Roll again!"

    return state
