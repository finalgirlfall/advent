from collections import Counter
import math

with open("ids.txt", "r", encoding="utf-8") as file:
  # Convert each ID to an integer as it is read
  ids = [int(line.strip()) for line in file if line.strip()]

# Extract just the top 3 IDs (ignoring their counts)
top_3_ids = [item_id for item_id, _ in Counter(ids).most_common(3)]

# Multiply the 3 IDs together
product = math.prod(top_3_ids)

print(f"Top 3 IDs: {top_3_ids}")
print(f"Product: {product}")