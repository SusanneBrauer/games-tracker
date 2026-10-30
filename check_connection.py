import os
import json

from dotenv import load_dotenv
from psnawp_api import PSNAWP

load_dotenv()

npsso = os.getenv("PSN_NPSSO")
online_id = os.getenv("PSN_ONLINE_ID")

if not npsso or not online_id:
    raise ValueError("Set PSN_NPSSO and PSN_ONLINE_ID in your .env file.")

psn = PSNAWP(npsso)

authenticated_user = psn.me()
# print(f"Authenticated as: {authenticated_user.online_id}")

target_user = psn.user(online_id=online_id)
print(f"Account: {target_user.online_id}")

trophy_game = list(target_user.trophy_titles(limit=1))

for title in trophy_game:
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
    with open(f"data/{title.np_communication_id}_{title.title_name}.json", 'w', encoding= "utf-8") as file:
        json.dump(game_dict, file, indent= 4)