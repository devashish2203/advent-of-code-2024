"""
--- Day 10: Hoof It ---
You all arrive at a Lava Production Facility on a floating island in the sky. As the others begin to search the massive industrial complex, you feel a small nose boop your leg and look down to discover a reindeer wearing a hard hat.

The reindeer is holding a book titled "Lava Island Hiking Guide". However, when you open the book, you discover that most of it seems to have been scorched by lava! As you're about to ask how you can help, the reindeer brings you a blank topographic map of the surrounding area (your puzzle input) and looks up at you excitedly.

Perhaps you can help fill in the missing hiking trails?

The topographic map indicates the height at each position using a scale from 0 (lowest) to 9 (highest). For example:

0123
1234
8765
9876
Based on un-scorched scraps of the book, you determine that a good hiking trail is as long as possible and has an even, gradual, uphill slope. For all practical purposes, this means that a hiking trail is any path that starts at height 0, ends at height 9, and always increases by a height of exactly 1 at each step. Hiking trails never include diagonal steps - only up, down, left, or right (from the perspective of the map).

You look up from the map and notice that the reindeer has helpfully begun to construct a small pile of pencils, markers, rulers, compasses, stickers, and other equipment you might need to update the map with hiking trails.

A trailhead is any position that starts one or more hiking trails - here, these positions will always have height 0. Assembling more fragments of pages, you establish that a trailhead's score is the number of 9-height positions reachable from that trailhead via a hiking trail. In the above example, the single trailhead in the top left corner has a score of 1 because it can reach a single 9 (the one in the bottom left).

This trailhead has a score of 2:

...0...
...1...
...2...
6543456
7.....7
8.....8
9.....9
(The positions marked . are impassable tiles to simplify these examples; they do not appear on your actual topographic map.)

This trailhead has a score of 4 because every 9 is reachable via a hiking trail except the one immediately to the left of the trailhead:

..90..9
...1.98
...2..7
6543456
765.987
876....
987....
This topographic map contains two trailheads; the trailhead at the top has a score of 1, while the trailhead at the bottom has a score of 2:

10..9..
2...8..
3...7..
4567654
...8..3
...9..2
.....01
Here's a larger example:

89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732
This larger example has 9 trailheads. Considering the trailheads in reading order, they have scores of 5, 6, 5, 3, 1, 3, 5, 3, and 5. Adding these scores together, the sum of the scores of all trailheads is 36.

The reindeer gleefully carries over a protractor and adds it to the pile. What is the sum of the scores of all trailheads on your topographic map?
"""

from dataclasses import dataclass
from pathlib import Path
from helpers.helpers import time_it, debug

@dataclass
class GridPoint:
    row: int
    column: int

    def __hash__(self):
        return hash((self.row, self.column))
@time_it
def main(file: str, debug_flag: bool):
    debug(debug_flag, file)
    input_grid, trail_heads = parse_input(file)
    debug(debug_flag, input_grid)
    debug(debug_flag, trail_heads)
    all_trail_ends: dict[GridPoint, list[GridPoint]] = {}
    for trail_head in trail_heads:
        debug(debug_flag, f"Find trails from {trail_head}")
        trail_ends = find_trails(input_grid, trail_head)
        all_trail_ends[trail_head] = trail_ends
    debug(debug_flag, all_trail_ends)
    total_rating = 0
    for trail_head, trail_ends in all_trail_ends.items():
        debug(debug_flag, f"Trail head {trail_head} has {len(trail_ends)} trail ends")
        total_rating += len(trail_ends)
    print(total_rating)



def find_trails(input_grid: list[list[int]], trail_head: GridPoint) -> list[GridPoint]:
    """
    DFS algorithm to find all the trails from a given trail head
    """
    trail_ends: list[GridPoint] = []
    stack: list[GridPoint] = [trail_head]
    while stack:
        current_point = stack.pop()
        current_height = input_grid[current_point.row][current_point.column]
        for direction in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_row = current_point.row + direction[0]
            new_column = current_point.column + direction[1]
            if new_row < 0 or new_row >= len(input_grid) or new_column < 0 or new_column >= len(input_grid[0]):
                continue
            if input_grid[new_row][new_column] == 9 and current_height == 8:
                trail_ends.append(GridPoint(new_row, new_column))
            elif input_grid[new_row][new_column] == current_height + 1:
                stack.append(GridPoint(new_row, new_column))
    return trail_ends

def parse_input(file: str):
    input_grid: list[list[int]] = []
    trail_heads: list[GridPoint] = []
    for row_index, line in enumerate(Path(file).read_text().splitlines()):
        for column_index, char in enumerate(line):
            if column_index == 0:
                input_grid.append([])
            value = int(char)
            input_grid[row_index].append(value)
            if value == 0:
                trail_heads.append(GridPoint(row_index, column_index))
    return input_grid, trail_heads

if __name__ == "__main__":
    global debug_flag
    debug_flag = False
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input-full.txt", debug_flag)