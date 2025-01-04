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
	# Get all lines before blank line
	rules = []
	i = 0
	while lines[i]:
		rules.append(tuple(lines[i].split("|")))
		i += 1

	# Get all lines after blank line
	page_lists = []
	i += 1
	while i < len(lines):
		page_lists.append(tuple(lines[i].split(",")))
		i += 1

	# Check if the page lists are in the right order
	middle_page_numbers = []
	for page_list in page_lists:
		ordered = True
		for rule in rules:
			# See if the rule is applicable
			try:
				indices = [page_list.index(x) for x in rule]
			except ValueError:
				continue
			# Check if the indices are in the right order
			if indices != sorted(indices):
				ordered = False
				break
		if ordered:
			middle_page_numbers.append(int(page_list[len(page_list) // 2]))

	return sum(middle_page_numbers)
