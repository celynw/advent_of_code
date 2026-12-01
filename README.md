# My solutions for [Advent of Code](https://adventofcode.com/)

[![GitHub repo file count (file extension)](https://img.shields.io/github/directory-file-count/celynw/advent_of_code/2021%2Fsolvers?type=file&extension=py&label=2021%20progress)](2021/solvers)\
[![GitHub repo file count (file extension)](https://img.shields.io/github/directory-file-count/celynw/advent_of_code/2022%2Fsolvers?type=file&extension=py&label=2022%20progress)](2022/solvers)\
[![GitHub repo file count (file extension)](https://img.shields.io/github/directory-file-count/celynw/advent_of_code/2023%2Fsolvers?type=file&extension=py&label=2023%20progress)](2023/solvers)\
[![GitHub repo file count (file extension)](https://img.shields.io/github/directory-file-count/celynw/advent_of_code/2024%2Fsolvers?type=file&extension=py&label=2024%20progress)](2024/solvers)\
[![GitHub repo file count (file extension)](https://img.shields.io/github/directory-file-count/celynw/advent_of_code/2025%2Fsolvers?type=file&extension=py&label=2025%20progress)](2025/solvers)\
[![GitHub repo file count (file extension)](https://img.shields.io/github/directory-file-count/celynw/advent_of_code/2026%2Fsolvers?type=file&extension=py&label=2026%20progress)](2026/solvers)

Certified AI-free..!

## Setup

```bash
uv venv -p 3.13
source .venv/bin/activate
uv sync
```

## Usage

```bash
./solve.py YEAR PUZZLE
```

where `YEAR` is `2021` onwards, and `PUZZLE` goes from `0` to `50`.

```text
$ ./solve.py --help

 Usage: solve.py [OPTIONS] YEAR PUZZLE

╭─ Arguments ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ *    year        INTEGER  Year of puzzle [default: None] [required]                                                                                                                                              │
│ *    puzzle      INTEGER  Puzzle number (2 per day) [default: None] [required]                                                                                                                                   │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --test  -t        Run with the test input and test against the answer                                                                                                                                            │
│ --help            Show this message and exit.                                                                                                                                                                    │
╰──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```
