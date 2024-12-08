"""
--- Part Two ---
Watching over your shoulder as you work, one of The Historians asks if you took the effects of resonant harmonics into your calculations.

Whoops!

After updating your model, it turns out that an antinode occurs at any grid position exactly in line with at least two antennas of the same frequency, regardless of distance. This means that some of the new antinodes will occur at the position of each antenna (unless that antenna is the only one of its frequency).

So, these three T-frequency antennas now create many antinodes:

T....#....
...T......
.T....#...
.........#
..#.......
..........
...#......
..........
....#.....
..........
In fact, the three T-frequency antennas are all exactly in line with two antennas, so they are all also antinodes! This brings the total number of antinodes in the above example to 9.

The original example now has 34 antinodes, including the antinodes that appear on every antenna:

##....#....#
.#.#....0...
..#.#0....#.
..##...0....
....0....#..
.#...#A....#
...#..#.....
#....#.#....
..#.....A...
....#....A..
.#........#.
...#......##
Calculate the impact of the signal using this updated model. How many unique locations within the bounds of the map contain an antinode?
"""

from dataclasses import dataclass
from pathlib import Path
from helpers.helpers import time_it, debug

@dataclass
class Antenna:
    row: int = -1
    column: int = -1
    frequency: str = ""

    def __hash__(self):
        return hash((self.row, self.column, self.frequency))

@time_it
def main(file: str, debug_flag: bool):
    debug(debug_flag,file)
    antenna_layout = parse_input(file)
    debug(debug_flag, antenna_layout)
    antenna_positions = get_antenna_positions(antenna_layout)
    debug(debug_flag, antenna_positions)
    antinode_positions_all = set()
    for frequency in antenna_positions:
        debug(debug_flag, f"Finding antinodes for frequency {frequency}")
        if frequency != "#":
            antinodes = find_all_antinodes_frequency(antenna_positions[frequency], len(antenna_layout), len(antenna_layout[0]))
            antinode_positions_all.update(antinodes)
    debug(debug_flag, antinode_positions_all)
    print(len(antinode_positions_all))
    # if antenna_positions.get("#"):
    #     assert antinode_positions_all == set(antenna_positions["#"]), "Antinode positions do not match"

def find_all_antinodes_frequency(antennas: list[Antenna], max_row: int, max_column: int) -> set[Antenna]:
    antinode_positions = set()
    for index in range(len(antennas)):
        current_antenna = antennas[index]
        for antenna in antennas[index+1:]:
            antinode_positions.update(find_antinodes_antenna(current_antenna, antenna, max_row, max_column))
    return antinode_positions

def find_antinodes_antenna(antenna1: Antenna, antenna2: Antenna, max_row: int, max_column: int) -> set[Antenna]:
    antinode_positions = set()
    if antenna1.frequency == antenna2.frequency:
        row_diff = antenna2.row - antenna1.row
        column_diff = antenna2.column - antenna1.column
        for antenna in [antenna1, antenna2]:
            max_range = max(max_row, max_column)
            for i in range(-1*max_range, max_range):
                row = antenna.row + i*row_diff
                column = antenna.column + i*column_diff
                if row < 0 or row >= max_row or column < 0 or column >= max_column:
                    continue
                antinode_positions.add(Antenna(row, column, "#"))
    return antinode_positions

def get_antenna_positions(antenna_layout):
    antenna_positions: dict[str, list[Antenna]] = {}
    for row in range(len(antenna_layout)):
        for column in range(len(antenna_layout[row])):
            frequency = antenna_layout[row][column]
            if frequency != ".":
                if frequency not in antenna_positions:
                    antenna_positions[frequency] = []
                antenna_positions[frequency].append(Antenna(row, column, frequency))
    return antenna_positions

def parse_input(file: str):
    raw_text = Path(file).read_text()
    text_grid = raw_text.splitlines()
    input_grid: list[list[str]] = []
    for row in text_grid:
        row_data = list(row)
        input_grid.append(row_data)
    return input_grid

if __name__ == "__main__":
    debug_flag = True
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input-full.txt", debug_flag)