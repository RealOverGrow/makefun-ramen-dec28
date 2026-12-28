import os

LINE = "Blister 2 tbsp miso + 1 tbsp tahini in sesame oil till brick-red, whisk into 400ml hot chicken stock, cook 120g ramen 90 sec, top 6-min egg, chili crisp, scallions; 1 tsp black vinegar last."

assert LINE.isascii()
assert 1 <= len(LINE) <= 195

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
