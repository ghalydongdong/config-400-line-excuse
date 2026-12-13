import os

ENTRY = "I added 400 lines of config so 'hello world' could be localized, feature-flagged, A/B tested, and emergency-rolled-back if the greeting ever offended production."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
