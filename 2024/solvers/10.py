def check_order(rules: list[str], page_list: list[str]) -> bool:
	"""
	Reorder the page list according to the rules.

	This will swap the indices of violating rules, and then recheck all rules.

	Parameters
	----------
	rules
		List of rules, where each rule is two page numbers which should be in order
	page_list
		List of page numbers. This list is mutable and will be reordered in place.

	Returns
	-------
		Whether the page list was reordered
	"""
	reordered = False
	while True:
		in_order = True
		for rule in rules:
			# See if the rule is applicable
			try:
				indices = [page_list.index(x) for x in rule]
			except ValueError:
				continue
			# Check if the indices are in the right order
			if indices != sorted(indices):
				# Swap these indices
				page_list[indices[0]], page_list[indices[1]] = page_list[indices[1]], page_list[indices[0]]
				reordered = True
				in_order = False
				break
		if in_order:
			break

	return reordered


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
		rules.append(lines[i].split("|"))
		i += 1

	# Get all lines after blank line
	page_lists = []
	i += 1
	while i < len(lines):
		page_lists.append(lines[i].split(","))
		i += 1

	# Check if the page lists are in the right order
	middle_page_numbers = [
		int(page_list[len(page_list) // 2]) for page_list in page_lists if check_order(rules, page_list)
	]

	return sum(middle_page_numbers)
