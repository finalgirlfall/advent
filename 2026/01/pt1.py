from collections import Counter
import math

with open("ids.txt", "r", encoding="utf-8") as file:
  ids = [int(line.strip()) for line in file if line.strip()]

top_3_ids = [item_id for item_id, _ in Counter(ids).most_common(3)]

product = math.prod(top_3_ids)

print(f"Top 3 IDs: {top_3_ids}")
print(f"Product: {product}")