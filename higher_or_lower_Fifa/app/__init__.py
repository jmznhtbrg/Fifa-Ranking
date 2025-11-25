from flask import Flask
from .data_loader import load_players


def create_app():
    app = Flask(__name__)
    # In production, use a secure random key from environment variable
    app.secret_key = "supersecretkey123"  # TODO: Change in production
    
    # Load players data
    try:
        players = load_players("Data/players_clean.csv")
        if not players:
            raise ValueError("No players loaded from CSV file")
        app.config["PLAYERS"] = players
    except Exception as e:
        # Log error in production
        print(f"Error loading players: {e}")
        app.config["PLAYERS"] = []

    # Register blueprints
    from app.auth.routes_auth import bp_auth
    from app.routes import bp as bp_main

    app.register_blueprint(bp_auth)
    app.register_blueprint(bp_main)

    return app
