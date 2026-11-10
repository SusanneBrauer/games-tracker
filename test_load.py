import unittest
import sqlite3
from database import get_connection, create_tables
from load import load_snapshot_to_database

class LoadTest(unittest.TestCase):
    def test_failed_snapshot_leaves_database_empty(self):
        connection = get_connection(":memory:")
        try:
            create_tables(connection)

            with self.assertRaises(sqlite3.IntegrityError):
                load_snapshot_to_database(connection, "test_data/invalid_earned_status.json")

            count_games = connection.execute("SELECT COUNT(*) FROM games").fetchone()[0]
            count_trophies = connection.execute("SELECT COUNT(*) FROM trophies").fetchone()[0]
            count_progress = connection.execute("SELECT COUNT(*) FROM player_progress").fetchone()[0]

            self.assertEqual(count_games, 0)
            self.assertEqual(count_trophies, 0)
            self.assertEqual(count_progress, 0)

        finally:
            connection.close()

    def test_loading_valid_snapshot_twice(self):
        connection = get_connection(":memory:")
        try:
            create_tables(connection)

            load_snapshot_to_database(connection,"test_data/valid_test_data.json")
            load_snapshot_to_database(connection,"test_data/valid_test_data.json")

            count_games = connection.execute("SELECT COUNT(*) FROM games").fetchone()[0]
            count_trophies = connection.execute("SELECT COUNT(*) FROM trophies").fetchone()[0]
            count_progress = connection.execute("SELECT COUNT(*) FROM player_progress").fetchone()[0]

            self.assertEqual(count_games, 1)
            self.assertEqual(count_trophies, 2)
            self.assertEqual(count_progress, 2)

        finally:
            connection.close()