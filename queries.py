from database import get_connection

def get_player_trophies(connection, player_id, game_id):
    cursor = connection.cursor()

    cursor.execute(
        """SELECT trophies.trophy_name, player_progress.earned, player_progress.earned_date
        FROM player_progress
        INNER JOIN trophies ON player_progress.trophy_id = trophies.trophy_id AND player_progress.game_id = trophies.game_id
        WHERE player_progress.player_id = ? AND player_progress.game_id = ?
        """, (player_id, game_id)
    )

    return cursor.fetchall()

def get_trophy_counts(connection, player_id, game_id):
    cursor = connection.cursor()

    cursor.execute(
        """SELECT earned, COUNT(*)
        FROM player_progress
        WHERE player_id = ? AND game_id = ?
        GROUP BY earned
        """, (player_id, game_id)
    )

    return cursor.fetchall()

if __name__ == "__main__":
    connection = get_connection(db_path= "games_tracker.db")
    try:
        player_trophies = get_player_trophies(connection, player_id= "DreamingSnoozles", game_id= "NPWR39867_00")
        player_trophy_count = get_trophy_counts(connection, player_id= "DreamingSnoozles", game_id= "NPWR40773_00")
    finally:
        connection.close()

    for trophy in player_trophies:
        print(f"Trophy: {trophy[0]} | Earned: {trophy[1]} | Earned On: {trophy[2]}")

    for earned, count in player_trophy_count:
        if earned == 0:
            print(f"Unearned -> {count}")
        if earned == 1:
            print(f"Earned -> {count}")