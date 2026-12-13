from datetime import datetime
import json
import loot_box

try:
  with open("save.json", "r") as f:
    hero = json.load(f)
except FileNotFoundError:
  hero = {"gold": 0, "bag": [], "last_opened": ""}

gold, item = loot_box.open_box()

hero["gold"] += gold
hero["bag"].append(item)
hero["last_opened"] = datetime.now().strftime("%Y-%m-%d %H:%M")

with open("save.json", "w") as f:
  json.dump(hero, f, indent=4)

print("Gold:", hero["gold"])
print("Bag:", hero["bag"])
print("Last opened:", hero["last_opened"])