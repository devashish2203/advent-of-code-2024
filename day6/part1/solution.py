"""
--- Day 6: Guard Gallivant ---
The Historians use their fancy device again, this time to whisk you all away to the North Pole prototype suit manufacturing lab... in the year 1518! It turns out that having direct access to history is very convenient for a group of historians.

You still have to be careful of time paradoxes, and so it will be important to avoid anyone from 1518 while The Historians search for the Chief. Unfortunately, a single guard is patrolling this part of the lab.

Maybe you can work out where the guard will go ahead of time so that The Historians can search safely?

You start by making a map (your puzzle input) of the situation. For example:

....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...
The map shows the current position of the guard with ^ (to indicate the guard is currently facing up from the perspective of the map). Any obstructions - crates, desks, alchemical reactors, etc. - are shown as #.

Lab guards in 1518 follow a very strict patrol protocol which involves repeatedly following these steps:

If there is something directly in front of you, turn right 90 degrees.
Otherwise, take a step forward.
Following the above protocol, the guard moves up several times until she reaches an obstacle (in this case, a pile of failed suit prototypes):

....#.....
....^....#
..........
..#.......
.......#..
..........
.#........
........#.
#.........
......#...
Because there is now an obstacle in front of the guard, she turns right before continuing straight in her new facing direction:

....#.....
........>#
..........
..#.......
.......#..
..........
.#........
........#.
#.........
......#...
Reaching another obstacle (a spool of several very long polymers), she turns right again and continues downward:

....#.....
.........#
..........
..#.......
.......#..
..........
.#......v.
........#.
#.........
......#...
This process continues for a while, but the guard eventually leaves the mapped area (after walking past a tank of universal solvent):

....#.....
.........#
..........
..#.......
.......#..
..........
.#........
........#.
#.........
......#v..
By predicting the guard's route, you can determine which specific positions in the lab will be in the patrol path. Including the guard's starting position, the positions visited by the guard before leaving the area are marked with an X:

....#.....
....XXXXX#
....X...X.
..#.X...X.
..XXXXX#X.
..X.X.X.X.
.#XXXXXXX.
.XXXXXXX#.
#XXXXXXX..
......#X..
In this example, the guard will visit 41 distinct positions on your map.

Predict the path of the guard. How many distinct positions will the guard visit before leaving the mapped area?
"""

from dataclasses import dataclass
from enum import Enum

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


def main():
    input_grid, start_position = parse_input()
    visited_positions = set()
    current_position = start_position
    visited_positions.add((current_position.row, current_position.column))
    while True:
        next_position = get_next_position(input_grid, current_position)
        if is_out_of_bounds(input_grid, next_position):
            print("Going Outside the grid")
            break

        if input_grid[next_position.row][next_position.column] == "#":
            print("Obstacle at ", next_position)
            next_direction = Directions.get_next_direction(current_position.direction)
            current_position = GridPoint(current_position.row, current_position.column, next_direction)
            continue
        current_position = next_position
        visited_positions.add((current_position.row, current_position.column))
    print(len(visited_positions))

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
    print("New position", new_position)
    return new_position



def parse_input():
    input_grid = []
    with open("input-full.txt") as f:
        lines = f.read().splitlines()
        guard_position = GridPoint()
        for row, line in enumerate(lines):
            direction, column_index = _find_guard_and_direction(line)
            if direction:
                guard_position = GridPoint(row, column_index, direction)
            input_grid.append(list(line))
    print(input_grid, guard_position)
    return input_grid, guard_position

def _find_guard_and_direction(cell_list: list[str]):
    for index, cell in enumerate(cell_list):
        if Directions.is_valid_direction(cell):
            return Directions(cell), index
    return None, -1

if __name__ == "__main__":
    main()