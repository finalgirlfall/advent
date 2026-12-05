def calculate_distance(program: str) -> int:
  color_positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

  current_pos = 0
  total_distance = 0

  # .strip() removes any trailing newlines or accidental spaces at the start/end
  for color in program.strip():
    target_pos = color_positions[color]

    if target_pos > current_pos:
      distance = target_pos - current_pos
    else:
      distance = (target_pos - current_pos) + 6

    total_distance += distance
    current_pos = target_pos

  return total_distance


# Open and read the text file
with open('input.txt', 'r', encoding='utf-8') as file:
  puzzle_input = file.read()

print('Total distance:', calculate_distance(puzzle_input))