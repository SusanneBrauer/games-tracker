import os
import json
from pathlib import Path

from dotenv import load_dotenv
from psnawp_api import PSNAWP

def connect_to_psn():
    load_dotenv()

    npsso = os.getenv("PSN_NPSSO")
    online_id = os.getenv("PSN_ONLINE_ID")

    if not npsso or not online_id:
        raise ValueError("Set PSN_NPSSO and PSN_ONLINE_ID in your .env file.")

    psn = PSNAWP(npsso)

    target_user = psn.user(online_id=online_id)

    return target_user

def get_game_list(target_user, limit = 1):
    account_games = list(target_user.trophy_titles(limit=limit))
    return account_games

def build_snapshots(account_games,target_user):
    games_data = []
    for title in account_games:
        game_dict = {}
        game_dict["player_id"] = target_user.online_id
        game_dict["game_id"] = title.np_communication_id
        game_dict["game_title"] = title.title_name
        game_dict["game_trophies"] = []
        trophies = list(target_user.trophies(
            np_communication_id= title.np_communication_id,
            platform= next(iter(title.title_platform)),
            include_progress= True
            ))
        for trophy in trophies:
            trophy_dict = {}
            trophy_dict["trophy_id"] = trophy.trophy_id
            trophy_dict["trophy_name"] = trophy.trophy_name
            trophy_dict["trophy_type"] = trophy.trophy_type.value
            trophy_dict["trophy_description"] = trophy.trophy_detail
            trophy_dict["trophy_earned_status"] = trophy.earned
            if trophy.earned_date_time is None:
                trophy_dict["trophy_earned_date"] = None
            else:
                trophy_dict["trophy_earned_date"] = trophy.earned_date_time.isoformat()
            game_dict["game_trophies"].append(trophy_dict)
        games_data.append(game_dict)
    return games_data

def save_snapshots(games_data, output_dir = "data"):
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for title_dict in games_data:
        file_path = output_path / f"{title_dict["game_id"]}_{title_dict["player_id"]}.json"
        with open(file_path, 'w', encoding= "utf-8") as file:
            json.dump(title_dict, file, indent= 4)

def get_snapshots(number_of_snapshots: int, output_dir = "data"):
    target_user = connect_to_psn()
    account_games = get_game_list(target_user, number_of_snapshots)
    games_data = build_snapshots(account_games, target_user)
    save_snapshots(games_data, output_dir)

if __name__ == "__main__":
    target_user = connect_to_psn()
    account_games = get_game_list(target_user)
    games_data = build_snapshots(account_games, target_user)
    save_snapshots(games_data)