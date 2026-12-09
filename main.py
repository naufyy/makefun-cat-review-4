import os

# One line, at most 199 characters: the cat's review of its human's life choices.
TEXT = (
    "He buys oat milk for his gut, protein bars for his gym, and the cheapest kibble "
    "that still photographs well. My bowl is a prop in his wellness era."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
