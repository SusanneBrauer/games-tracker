from database import get_connection, create_tables
from extract import get_snapshots
from load import load_snapshot_to_database
from queries import get_trophy_counts
from pathlib import Path

def load_snapshot_folder(database_path, snapshot_dir):
    connection = get_connection(db_path=database_path)
    try:
        create_tables(connection)
        for snapshot_path in sorted(Path(snapshot_dir).glob("*.json")):
            (player_id, game_id) = load_snapshot_to_database(connection, snapshot_path)
            player_trophy_count = get_trophy_counts(connection, player_id, game_id)
            print(f"Game: {game_id} for Player: {player_id}")
            for earned, count in player_trophy_count:
                if earned == 0:
                    print(f"Unearned -> {count}")
                if earned == 1:
                    print(f"Earned -> {count}")
    finally:
        connection.close()

def main(snapshot_dir, database_path):
    while True:
        number_of_imports = input("How many games would you like to import? ")
        try:
            number_of_imports = int(number_of_imports)
        except ValueError:
            print("Please enter a number.")
            continue
        if number_of_imports > 0:
            break
        else:
            print("Please enter a number greater than 0.")
    get_snapshots(number_of_imports, snapshot_dir)
    
    load_snapshot_folder(database_path, snapshot_dir)

if __name__ == "__main__":
    main("data", "games_tracker.db")