"""
--- Part Two ---
While The Historians begin working around the guard's patrol route, you borrow their fancy device and step outside the lab. From the safety of a supply closet, you time travel through the last few months and record the nightly status of the lab's guard post on the walls of the closet.

Returning after what seems like only a few seconds to The Historians, they explain that the guard's patrol area is simply too large for them to safely search the lab without getting caught.

Fortunately, they are pretty sure that adding a single new obstruction won't cause a time paradox. They'd like to place the new obstruction in such a way that the guard will get stuck in a loop, making the rest of the lab safe to search.

To have the lowest chance of creating a time paradox, The Historians would like to know all of the possible positions for such an obstruction. The new obstruction can't be placed at the guard's starting position - the guard is there right now and would notice.

In the above example, there are only 6 different positions where a new obstruction would cause the guard to get stuck in a loop. The diagrams of these six situations use O to mark the new obstruction, | to show a position where the guard moves up/down, - to show a position where the guard moves left/right, and + to show a position where the guard moves both up/down and left/right.

Option one, put a debuging press next to the guard's starting position:

....#.....
....+---+#
....|...|.
..#.|...|.
....|..#|.
....|...|.
.#.O^---+.
........#.
#.........
......#...
Option two, put a stack of failed suit prototypes in the bottom right quadrant of the mapped area:


....#.....
....+---+#
....|...|.
..#.|...|.
..+-+-+#|.
..|.|.|.|.
.#+-^-+-+.
......O.#.
#.........
......#...
Option three, put a crate of chimney-squeeze prototype fabric next to the standing desk in the bottom right quadrant:

....#.....
....+---+#
....|...|.
..#.|...|.
..+-+-+#|.
..|.|.|.|.
.#+-^-+-+.
.+----+O#.
#+----+...
......#...
Option four, put an alchemical retroencabulator near the bottom left corner:

....#.....
....+---+#
....|...|.
..#.|...|.
..+-+-+#|.
..|.|.|.|.
.#+-^-+-+.
..|...|.#.
#O+---+...
......#...
Option five, put the alchemical retroencabulator a bit to the right instead:

....#.....
....+---+#
....|...|.
..#.|...|.
..+-+-+#|.
..|.|.|.|.
.#+-^-+-+.
....|.|.#.
#..O+-+...
......#...
Option six, put a tank of sovereign glue right next to the tank of universal solvent:

....#.....
....+---+#
....|...|.
..#.|...|.
..+-+-+#|.
..|.|.|.|.
.#+-^-+-+.
.+----++#.
#+----++..
......#O..
It doesn't really matter what you choose to use as an obstacle so long as you and The Historians can put it into position without the guard noticing. The important thing is having enough options that you can find one that minimizes time paradoxes, and in this example, there are 6 different positions you could choose.

You need to get the guard stuck in a loop by adding a single new obstruction. How many different positions could you choose for this obstruction?
"""

import copy
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from helpers.helpers import debug, time_it

class Directions(Enum):
    UP = "^"
    RIGHT = ">"
    DOWN = "v"
    LEFT = "<"

    @staticmethod
    def is_valid_direction(char: str):
        return char in [direction.value for direction in Directions]

    @staticmethod
    def get_next_direction(direction) -> 'Directions':
        match direction:
            case Directions.UP:
                return Directions.RIGHT
            case Directions.RIGHT:
                return Directions.DOWN
            case Directions.DOWN:
                return Directions.LEFT
            case Directions.LEFT:
                return Directions.UP
            case _:
                raise ValueError("Invalid direction")

@dataclass
class GridPoint:
    row: int = -1
    column: int = -1
    direction: Directions | None = None

    def __hash__(self):
        return hash((self.row, self.column, self.direction.value))

@time_it
def main(file: str, debug_flag: bool):
    input_grid, start_position = parse_input(file)

    looping_obstacles = set()
    _, visited_positions, visited_orientations = traverse_grid(input_grid, start_position, set())
    print("Visited positions", len(visited_positions))
    for (row_index, column_index), direction in visited_positions.items():
        debug(debug_flag, row_index, column_index, direction)
        if (row_index, column_index) == (start_position.row, start_position.column):
            continue
        if input_grid[row_index][column_index] == "#":
            continue

        new_input_grid = copy.deepcopy(input_grid)
        new_input_grid[row_index][column_index] = "#"
        new_start_position = get_previous_position(new_input_grid, GridPoint(row_index, column_index, direction))
        assert is_out_of_bounds(new_input_grid, new_start_position) is False, "New start position is out of bounds"
        escaped_grid, _, _ = traverse_grid(new_input_grid, new_start_position, visited_orientations)
        debug(debug_flag, "Obstacle placed at", row_index, column_index, escaped_grid)
        if not escaped_grid:
            looping_obstacles.add((row_index, column_index))
    debug(debug_flag, looping_obstacles)
    print(len(looping_obstacles))

def get_previous_position(input_grid: list[list[str]], current_position: GridPoint) -> GridPoint:
    assert current_position.direction is not None
    row, column = current_position.row, current_position.column
    match current_position.direction:
        case Directions.UP:
            row += 1
        case Directions.RIGHT:
            column -= 1
        case Directions.DOWN:
            row -= 1
        case Directions.LEFT:
            column += 1
    new_position = GridPoint(row, column, current_position.direction)
    return new_position

@time_it
def traverse_grid(input_grid, start_position, original_visited_orientations: set[GridPoint]):
    visited_positions: dict[tuple[int, int], Directions] = {}
    visited_orientations = set()
    current_position = start_position
    visited_positions[(current_position.row, current_position.column)] = current_position.direction
    visited_orientations.add(current_position)

    escaped_grid = False
    while True:
        next_position = get_next_position(input_grid, current_position)
        if is_out_of_bounds(input_grid, next_position):
            debug(debug_flag, "Going Outside the grid")
            escaped_grid = True
            break
        if input_grid[next_position.row][next_position.column] == "#":
            # debug("Obstacle at ", next_position)
            next_direction = Directions.get_next_direction(current_position.direction)
            current_position = GridPoint(current_position.row, current_position.column, next_direction)
        else:
            current_position = next_position
        assert current_position is not None
        if current_position in visited_orientations:
            debug(debug_flag, "Loop detected")
            break
        if visited_positions.get((current_position.row, current_position.column), None) is None:
            visited_positions[(current_position.row, current_position.column)] = current_position.direction
        visited_orientations.add(current_position)
    return escaped_grid, visited_positions, visited_orientations

def is_out_of_bounds(input_grid: list[list[str]], current_position: GridPoint) -> bool:
    return current_position.row < 0 or current_position.row >= len(input_grid) or current_position.column < 0 or current_position.column >= len(input_grid[0])

def get_next_position(input_grid: list[list[str]], current_position: GridPoint) -> GridPoint:
    assert current_position.direction is not None
    row, column = current_position.row, current_position.column
    match current_position.direction:
        case Directions.UP:
            row -= 1
        case Directions.RIGHT:
            column += 1
        case Directions.DOWN:
            row += 1
        case Directions.LEFT:
            column -= 1
    new_position = GridPoint(row, column, current_position.direction)
    return new_position



def parse_input(file:str):
    input_grid = []
    with open(file) as f:
        lines = f.read().splitlines()
        guard_position = GridPoint()
        for row, line in enumerate(lines):
            direction, column_index = _find_guard_and_direction(line)
            if direction:
                guard_position = GridPoint(row, column_index, direction)
            input_grid.append(list(line))
    debug(debug_flag, input_grid, guard_position)
    return input_grid, guard_position

def _find_guard_and_direction(cell_list):
    for index, cell in enumerate(cell_list):
        if Directions.is_valid_direction(cell):
            return Directions(cell), index
    return None, -1

if __name__ == "__main__":
    cwd = Path(__file__).parent.as_posix()
    global debug_flag
    debug_flag = False
    main(cwd+"/input-full.txt", debug_flag)