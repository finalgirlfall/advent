from collections import Counter


def calculate_max_distance_fast(program: str) -> int:
  color_positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

  cleaned_program = program.replace('\n', '').strip()
  counts = Counter(cleaned_program)

  current_pos = 0
  total_distance = 0

  for _ in range(6):
    best_color = None
    max_dist = -1

    for color, count in counts.items():
      if count > 0:
        dist = (color_positions[color] - current_pos - 1) % 6 + 1
        if dist > max_dist:
          max_dist = dist
          best_color = color

    if best_color is None:
      break

    count = counts[best_color]
    total_distance += max_dist + (count - 1) * 6

    counts[best_color] = 0
    current_pos = color_positions[best_color]

  return total_distance

print(calculate_max_distance_fast('rybryb'))  # 32
print(calculate_max_distance_fast('vrvbvg'))  # 33
print(calculate_max_distance_fast('groovyyoyo'))  # 55
print(calculate_max_distance_fast('roygbvroygbvroygbv'))  # 103

with open('input.txt', 'r', encoding='utf-8') as file:
  puzzle_input = file.read()

print('Optimized Part 2 Total distance:', calculate_max_distance_fast(puzzle_input))