# Game-Tracker
## About
ETL-pipeline to get trophy data from PlayStation Network accounts.
## Pipeline details
Stage | Description |
------|---------------|
Extract | Contacts PSN and gets game, trophy and player information |
Transform | select the required fields, build a dictionary, convert data into the intended formats and handle missing dates. Save interim snapshot of dictionary |
Load | Read snapshot data and insert or update data in SQLite tables |
## Test
automated test for error handling with invalid data and test that loading the same data twice is not creating duplicate records: `py -m unittest test_load -v`