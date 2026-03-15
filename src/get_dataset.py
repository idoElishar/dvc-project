import json
import shutil
import os

dataset_name = input("Dataset name: ").strip()

with open("datasets_catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

found = None
for d in catalog:
    if d["name"] == dataset_name:
        found = d
        break

if not found:
    print("Dataset not found")
    exit()

source_path = found["path"]
target_path = f"data/{dataset_name}.csv"

os.makedirs("data", exist_ok=True)
shutil.copy(source_path, target_path)

print(f"Dataset downloaded to {target_path}")