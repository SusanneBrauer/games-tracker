import json
import sqlite3
from database import get_connection

def load_snapshot_to_database(connection, snapshot_path):
    # load JSON file
    with open(snapshot_path, "r", encoding= "utf-8") as loaded_file:
        loaded_data = json.load(loaded_file)
    with connection:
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
    
    return loaded_data["player_id"], loaded_data["game_id"]

if __name__ == "__main__":
    connection = get_connection(db_path= "games_tracker.db")
    
    try:
        load_snapshot_to_database(connection, snapshot_path= "data/NPWR39846_00_DreamingSnoozles.json")
    except sqlite3.IntegrityError as error:
        print(f"The snap shot included in valid data, therefore no data was loaded in to the database. Loading Error: {error}")
    finally:
        connection.close()