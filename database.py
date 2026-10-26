import sqlite3

connection = sqlite3.connect("games_tracker.db")

connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

cursor.execute(
    """CREATE TABLE IF NOT EXISTS trophies (
        game_id TEXT NOT NULL,
        trophy_id INT NOT NULL,
        trophy_name TEXT,
        trophy_description TEXT,
        trophy_type TEXT,
        PRIMARY KEY (game_id, trophy_id),
        FOREIGN KEY (game_id) REFERENCES games(game_id)
    )
    """
)

cursor.execute(
    """CREATE TABLE IF NOT EXISTS games (
        game_id TEXT NOT NULL,
        game_title TEXT NOT NULL,
        PRIMARY KEY (game_id)
    )
    """
)

cursor.execute(
    """CREATE TABLE IF NOT EXISTS player_progress (
        player_id TEXT NOT NULL,
        game_id TEXT NOT NULL,
        trophy_id INT NOT NULL,
        earned INTEGER NOT NULL CHECK (EARNED IN (0, 1)),
        earned_date TEXT,
        PRIMARY KEY (player_id, game_id, trophy_id),
        FOREIGN KEY (game_id, trophy_id) REFERENCES trophies(game_id, trophy_id)
    )
    """
)