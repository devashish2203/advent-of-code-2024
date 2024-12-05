"""
--- Part Two ---
The Elf looks quizzically at you. Did you misunderstand the assignment?

Looking for the instructions, you flip over the word search to find that this isn't actually an XMAS puzzle; it's an X-MAS puzzle in which you're supposed to find two MAS in the shape of an X. One way to achieve that is like this:

M.S
.A.
M.S
Irrelevant characters have again been replaced with . in the above diagram. Within the X, each MAS can be written forwards or backwards.

Here's the same example from before, but this time all of the X-MASes have been kept instead:

.M.S......
..A..MSMS.
.M.S.MAA..
..A.ASMSM.
.M.S.M....
..........
S.S.S.S.S.
.A.A.A.A..
M.M.M.M.M.
..........
In this example, an X-MAS appears 9 times.

Flip the word search from the instructions back over to the word search side and try again. How many times does an X-MAS appear?
"""

from pathlib import Path

def main():
    input_grid = parse_input()
    xmas_count = 0
    for row in range(len(input_grid)):
        for column in range(len(input_grid[0])):
            if input_grid[row][column] == "A":
                xmas_count += check_mas(input_grid, row, column)
    print(xmas_count)

def check_mas(input_grid, row, column):
    if row-1 < 0 or row+1 >= len(input_grid) or column-1 < 0 or column+1 >= len(input_grid[0]):
        return 0
    left_cross = input_grid[row-1][column-1] + input_grid[row][column] + input_grid[row+1][column+1]
    right_cross = input_grid[row-1][column+1] + input_grid[row][column] + input_grid[row+1][column-1]
    if (left_cross == "MAS" or left_cross == "SAM") and (right_cross == "MAS" or right_cross == "SAM"):
        return 1
    return 0


def parse_input():
    raw_text = Path("input-full.txt").read_text()
    text_grid = raw_text.splitlines()
    input_grid: list[list[str]] = []
    for row in text_grid:
        row_data = list(row)
        input_grid.append(row_data)
    return input_grid



if __name__ == "__main__":
    main()