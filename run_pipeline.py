from database import get_connection, create_tables
from load import load_snapshot_to_database
from queries import get_trophy_counts

def main(snapshot_path, database_path):
    connection = get_connection(db_path=database_path)
    try:
        create_tables(connection)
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

if __name__ == "__main__":
    main("data/NPWR40773_00_Brotato.json", "games_tracker.db")
    main("data/NPWR39867_00_DreamingSnoozles.json", "games_tracker.db")