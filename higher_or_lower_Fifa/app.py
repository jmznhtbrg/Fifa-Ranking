from flask import Flask, render_template
import pandas as pd
import random

app = Flask(__name__)

# Load the player data
players_df = pd.read_csv("FIFA_Dataset_Players.csv")

@app.route('/')
def index():
    # Pick two random players
    player1, player2 = random.sample(players_df.to_dict('records'), 2)
    return render_template("index.html", player1=player1, player2=player2)

if __name__ == '__main__':
    app.run(debug=True)




