import json

with open("app/data/tender_catalog.json", "r") as f:
    data = json.load(f)

print("Total tenders loaded:", len(data))
print("First tender title:", data[0]["title"])
