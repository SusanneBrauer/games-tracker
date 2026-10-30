import sqlite3

connection = sqlite3.connect("games_tracker.db")

cursor = connection.cursor()

cursor.execute(
    """SELECT trophies.trophy_name, player_progress.earned, player_progress.earned_date
    FROM player_progress
    INNER JOIN trophies ON player_progress.trophy_id = trophies.trophy_id AND player_progress.game_id = trophies.game_id
    WHERE player_progress.player_id = ? AND player_progress.game_id = ?
    """, ("DreamingSnoozles", "NPWR40773_00")
)

result = cursor.fetchall()

for row in result:
    print(f"Trophy: {row[0]} | Earned: {row[1]} | Earned On: {row[2]}")

cursor.execute(
    """SELECT earned, COUNT(*)
    FROM player_progress
    WHERE player_id = ? AND game_id = ?
    GROUP BY earned
    """, ("DreamingSnoozles", "NPWR40773_00")
)

result = cursor.fetchall()

for earned, count in result:
    if earned == 0:
        print(f"Unearned -> {count}")
    if earned == 1:
        print(f"Earned -> {count}")


connection.close()