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
	search_str = char_order
	current_char = "r"
	total_distance = 0
	while line:
		target_char = line.pop(0)
		idx = search_str.find(current_char)
		search_str = search_str[idx:]

		idx = search_str.find(target_char)
		if idx == -1:
			search_str += char_order
			idx = search_str.find(target_char)
		elif not idx:
			search_str += char_order
			idx = search_str[1:].find(current_char) + 1
		total_distance += idx
		search_str = search_str[idx:]

		current_char = target_char

	return total_distance
