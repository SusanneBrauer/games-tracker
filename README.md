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
`py -m unittest test_load -v`

Automated tests cover:
- rolling back the entire snapshot load when invalid data causes a failure
- duplicate prevention
- updating earned status and dates

## Future Improvements
- [ ] Track successfully loaded snapshots and skip unchanged files on later runs