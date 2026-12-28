import os

ENTRY = (
    "My third rib had clicked at every opening since March, so when the "
    "6:03 gust hit, it simply talked the other seven into folding."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
