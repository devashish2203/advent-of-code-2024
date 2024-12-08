"""
--- Day 8: Resonant Collinearity ---
You find yourselves on the roof of a top-secret Easter Bunny installation.

While The Historians do their thing, you take a look at the familiar huge antenna. Much to your surprise, it seems to have been reconfigured to emit a signal that makes people 0.1% more likely to buy Easter Bunny brand Imitation Mediocre Chocolate as a Christmas gift! Unthinkable!

Scanning across the city, you find that there are actually many such antennas. Each antenna is tuned to a specific frequency indicated by a single lowercase letter, uppercase letter, or digit. You create a map (your puzzle input) of these antennas. For example:

............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............
The signal only applies its nefarious effect at specific antinodes based on the resonant frequencies of the antennas. In particular, an antinode occurs at any point that is perfectly in line with two antennas of the same frequency - but only when one of the antennas is twice as far away as the other. This means that for any pair of antennas with the same frequency, there are two antinodes, one on either side of them.

So, for these two antennas with frequency a, they create the two antinodes marked with #:

..........
...#......
..........
....a.....
..........
.....a....
..........
......#...
..........
..........
Adding a third antenna with the same frequency creates several more antinodes. It would ideally add four antinodes, but two are off the right side of the map, so instead it adds only two:

..........
...#......
#.........
....a.....
........a.
.....a....
..#.......
......#...
..........
..........
Antennas with different frequencies don't create antinodes; A and a count as different frequencies. However, antinodes can occur at locations that contain antennas. In this diagram, the lone antenna with frequency capital A creates no antinodes but has a lowercase-a-frequency antinode at its location:

..........
...#......
#.........
....a.....
........a.
.....a....
..#.......
......A...
..........
..........
The first example has antennas with two different frequencies, so the antinodes they create look like this, plus an antinode overlapping the topmost A-frequency antenna:

......#....#
...#....0...
....#0....#.
..#....0....
....0....#..
.#....A.....
...#........
#......#....
........A...
.........A..
..........#.
..........#.
Because the topmost A-frequency antenna overlaps with a 0-frequency antinode, there are 14 total unique locations that contain an antinode within the bounds of the map.

Calculate the impact of the signal. How many unique locations within the bounds of the map contain an antinode?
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
            i = 1
            row1 = antenna.row + i*row_diff
            row2 = antenna.row - i*row_diff
            if row1 < 0 or row1 >= max_row or row2 < 0 or row2 >= max_row:
                continue
            column1 = antenna.column + i*column_diff
            column2 = antenna.column - i*column_diff
            if column1 < 0 or column1 >= max_column or column2 < 0 or column2 >= max_column:
                continue
            if Antenna(row1, column1, antenna.frequency) not in [antenna1, antenna2]:
                antinode_positions.add(Antenna(row1, column1, "#"))
            if Antenna(row2, column2, antenna.frequency) not in [antenna1, antenna2]:
                antinode_positions.add(Antenna(row2, column2, "#"))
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
    debug_flag = False
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input-full.txt", debug_flag)