import os
text = "Tomato egg stir-fry: salt the tomatoes first, cook them until they melt into sauce, then fold in barely-set eggs so it tastes like home, not ketchup."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
