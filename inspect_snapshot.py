import json

with open("data/NPWR40773_00_Brotato.json", "r", encoding= "utf-8") as file:
    game_dict = json.load(file)

locked_trophies = 0
unlocked_trophies = 0

for trophy in game_dict["game_trophies"]:
    if trophy["trophy_earned_status"]:
        unlocked_trophies += 1
    else:
        locked_trophies += 1

print(f"{game_dict["game_title"]} - {len(game_dict["game_trophies"])} Trophies")
print(f"Earned: {unlocked_trophies} | Unearned: {locked_trophies}")