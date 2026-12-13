import os

ENTRY = "The 400 lines are config so 'hello world' can be localized, feature-flagged, A/B-tested, and rolled back in one click if the greeting offends production."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
