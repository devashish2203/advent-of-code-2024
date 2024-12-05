"""
--- Day 4: Ceres Search ---
"Looks like the Chief's not here. Next!" One of The Historians pulls out a device and pushes the only button on it. After a brief flash, you recognize the interior of the Ceres monitoring station!

As the search for the Chief continues, a small Elf who lives on the station tugs on your shirt; she'd like to know if you could help her with her word search (your puzzle input). She only has to find one word: XMAS.

This word search allows words to be horizontal, vertical, diagonal, written backwards, or even overlapping other words. It's a little unusual, though, as you don't merely need to find one instance of XMAS - you need to find all of them. Here are a few ways XMAS might appear, where irrelevant characters have been replaced with .:


..X...
.SAMX.
.A..A.
XMAS.S
.X....
The actual word search will be full of letters instead. For example:

MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX
In this word search, XMAS occurs a total of 18 times; here's the same word search again, but where letters not involved in any XMAS have been replaced with .:

....XXMAS.
.SAMXMS...
...S..A...
..A.A.MS.X
XMASAMX.MM
X.....XA.A
S.S.S.S.SS
.A.A.A.A.A
..M.M.M.MM
.X.X.XMASX
Take a look at the little Elf's word search. How many times does XMAS appear?
"""

from pathlib import Path

def main():
    input_grid = parse_input()
    xmas_count = 0
    for row in range(len(input_grid)):
        for column in range(len(input_grid[0])):
            if input_grid[row][column] == "X":
                xmas_count += check_xmas(input_grid, row, column)
    print(xmas_count)

def check_xmas(grid: list[list[str]], row: int, column: int) -> int:
    xmas_count = 0
    for row_offset in range(-1, 2):
        for column_offset in range(-1, 2):
            if row_offset == 0 and column_offset == 0:
                continue
            xmas_count += check_direction(grid, row, column, row_offset, column_offset)
    return xmas_count

def check_direction(grid: list[list[str]], row: int, column: int, row_offset: int, column_offset: int) -> int:
    print("row", grid[row])
    print("column", [grid[i][column] for i in range(len(grid))] )
    print("check_direction", row, column, row_offset, column_offset)
    if column_offset==0:
        # Check row
        word = ""
        for index in range(0,4):
            check_index = column+(index*row_offset)
            if check_index < 0 or check_index >= len(grid[0]):
                return 0
            word += grid[row][check_index]
        print("row", row_offset, word)
        if word == "XMAS":
            return 1
    elif row_offset==0:
        word = ""
        for index in range(0,4):
            check_index = row+(index*column_offset)
            if check_index < 0 or check_index >= len(grid):
                return 0
            word += grid[check_index][column]
        print("column", column_offset, word)
        if word == "XMAS":
            return 1
    else:
        # Check Diagonal
        word = ""
        for index in range(0,4):
            row_index = row+(index*row_offset)
            column_index = column+(index*column_offset)
            if row_index < 0 or row_index >= len(grid) or column_index < 0 or column_index >= len(grid[0]):
                return 0
            word += grid[row_index][column_index]
            print("diagonal", row_offset, column_offset, word)
            if word == "XMAS":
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