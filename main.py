import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I didn't forget the meeting — I attended the one in my head, and honestly, I crushed it.")
