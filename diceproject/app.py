from flask import Flask, render_template, request, session
from games.dice_game import start_new_game, get_roll, play_turn

app = Flask(__name__)
app.secret_key = "dev-secret-key"

@app.route("/", methods=["GET", "POST"])
def dice():
    if "game" not in session:
        session["game"] = start_new_game()

    game = session["game"]

    if request.method == "POST":
        action = request.form.get("action")

        if action == "new":
            game = start_new_game()

        elif action == "roll":
            user_roll = request.form.get("roll_value")
            roll, err = get_roll(user_roll)

            if err:
                game["error"] = err
            else:
                game = play_turn(game, roll)

        session["game"] = game

    return render_template("dice.html", game=game)

if __name__ == "__main__":
    app.run(debug=True)
