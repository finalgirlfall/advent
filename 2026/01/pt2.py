from collections import Counter
import math

with open("ids.txt", "r", encoding="utf-8") as file:
  items = [int(line.strip()) for line in file if line.strip()]

counts = Counter(items)

least_3_ids = [item for item, _ in counts.most_common()[:-4:-1]]

product = math.prod(least_3_ids)

print(f"Least common 3 IDs: {least_3_ids}")
print(f"Product: {product}")