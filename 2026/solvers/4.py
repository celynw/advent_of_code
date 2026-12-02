def solve(lines: list[str]) -> int:
	"""
	Print and return the solution. Called by ../../solve.py.

	Parameters
	----------
	lines
		Puzzle input, as a list of line strings

	Returns
	-------
		Puzzle solution
	"""
	line = list(lines[0])
	char_order = "roygbv"  # Note: No 'i'!
	current_char = "r"
	new_line = ""
	total_distance = 0

	while line:
		offset = 0
		while offset > -len(char_order):
			target_char = char_order[char_order.index(current_char) + offset]
			idx = "".join(line).find(target_char)
			if idx > -1:
				current_char = line.pop(idx)
				new_line += current_char
				total_distance += len(char_order) + offset
				break
			offset -= 1

	return total_distance
