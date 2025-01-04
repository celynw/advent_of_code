#!/usr/bin/env python3
import importlib
import sys
from pathlib import Path
from typing import Annotated, cast

import typer
from colorama import Fore
from kellog import error


def _main(
	year: Annotated[int, typer.Argument(help="Year of puzzle")],
	puzzle: Annotated[int, typer.Argument(help="Puzzle number (2 per day)")],
	*,
	test: Annotated[
		bool,
		typer.Option("--test", "-t", help="Run with the test input and test against the answer"),
	] = False,
) -> None:
	try:
		solver = importlib.import_module(f"{year}.solvers.{puzzle}")
	except ModuleNotFoundError:
		error(f"Solver {year}/solvers/{puzzle}.py not found")
		sys.exit(1)

	lines = _read_input(Path(cast(str, solver.__file__)), test=test)
	result = solver.solve(lines)

	if test:
		with (Path(__file__).parent / str(year) / "examples" / "answers.txt").open() as file:
			answers = file.read().splitlines()
		try:
			answer = int(answers[puzzle - 1])
		except ValueError:
			answer = answers[puzzle - 1]
		status = f"{Fore.GREEN}[PASS]{Fore.RESET}" if answer == result else f"{Fore.RED}[FAIL]{Fore.RESET}"
		print(f"{status} result: {Fore.YELLOW}{result}{Fore.RESET}, answer: {Fore.GREEN}{answer}{Fore.RESET}")
	else:
		print(result)


def _read_input(path: Path, *, test: bool = False) -> list[str]:
	parent = "examples" if test else "puzzle_input"
	path = path.parent.parent / parent / f"{path.stem}.txt"

	with path.open() as file:
		return file.read().splitlines()


if __name__ == "__main__":
	typer.run(_main)
