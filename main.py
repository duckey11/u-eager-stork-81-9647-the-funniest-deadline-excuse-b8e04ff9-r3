import os

ENTRY = "I finished on time, then my Roomba ate the charger, buried my laptop under the sofa, and it does my job better."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
