import json
import sqlite3

# load JSON file
with open("data/NPWR40773_00_Brotato.json", "r", encoding= "utf-8") as loaded_file:
    loaded_data = json.load(loaded_file)

# connect to 'games_tracker.db'
connection = sqlite3.connect("games_tracker.db")
# enable foreign keys
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

cursor.execute(
    """INSERT INTO games (
        game_id,
        game_title
    ) VALUES 
    (?, ?)
    ON CONFLICT(game_id) DO UPDATE SET
        game_title = excluded.game_title
    """, (loaded_data["game_id"],loaded_data["game_title"])
)

for trophy in loaded_data["game_trophies"]:
    cursor.execute(
        """INSERT INTO trophies(
            game_id,
            trophy_id,
            trophy_name,
            trophy_description,
            trophy_type
        ) VALUES
        (?, ?, ?, ?, ?)
        ON CONFLICT(game_id, trophy_id) DO UPDATE SET
            trophy_name = excluded.trophy_name,
            trophy_description = excluded.trophy_description,
            trophy_type = excluded.trophy_type
        """, (loaded_data["game_id"], trophy["trophy_id"],trophy["trophy_name"], trophy["trophy_description"], trophy["trophy_type"])
    )

    cursor.execute(
        """INSERT INTO player_progress(
            player_id,
            game_id,
            trophy_id,
            earned,
            earned_date
        ) VALUES
        (?, ?, ?, ?, ?)
        ON CONFLICT(player_id, game_id, trophy_id) DO UPDATE SET
            earned = excluded.earned,
            earned_date = excluded.earned_date
        """, (loaded_data["player_id"], loaded_data["game_id"], trophy["trophy_id"], trophy["trophy_earned_status"], trophy["trophy_earned_date"])
    )

connection.commit()

cursor.execute(
    """SELECT game_id, game_title
    FROM games
    """
)

result = cursor.fetchall()

for record in result:
    print(f"{record[0]} - {record[1]}")

connection.close()