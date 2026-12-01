import math
import operator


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
	counts = {}
	for kind in lines:
		if kind not in counts:
			counts[kind] = 1
		else:
			counts[kind] += 1
	counts_freq = sorted(counts.items(), key=operator.itemgetter(1), reverse=True)

	return math.prod([int(k) for k in dict(counts_freq)][:3])
