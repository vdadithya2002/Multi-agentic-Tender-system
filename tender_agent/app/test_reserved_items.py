import json

with open("app/data/reserved_items.json", "r") as f:
    data = json.load(f)

items = data["reserved_items"]

print("Total reserved items:", len(items))
print("Sample item:", items[0])
