# Advent of Code 2026 Solutions in Python

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python, with a short write-up of the approach for each day.

Source code: [github.com/prapti-sh/AdventOfCode_26](https://github.com/prapti-sh/AdventOfCode_26)

| Day | Solution | Approach |
|-----|----------|----------|
| 1 | [Day 1](Day_1/) | Count how often each ID appears with a dictionary, sort by frequency, multiply the top three and bottom three. |
| 2 | [Day 2](Day_2/) | Walk a six-color wheel and add the forward distance between consecutive colors, wrapping around with modular arithmetic. |
| 3 | [Day 3](Day_3/) | Scan the grid for `#` cells that form the corners of axis-aligned squares (Part 1) and rotated squares (Part 2). |

## Running

Put your puzzle input in `Day_N/input.txt` (inputs are not committed), then run:

```bash
cd Day_1
python Day_1.py
```
