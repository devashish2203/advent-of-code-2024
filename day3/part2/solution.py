"""
--- Part Two ---
As you scan through the corrupted memory, you notice that some of the conditional statements are also still intact. If you handle some of the uncorrupted conditional statements in the program, you might be able to get an even more accurate result.

There are two new instructions you'll need to handle:

The do() instruction enables future mul instructions.
The don't() instruction disables future mul instructions.
Only the most recent do() or don't() instruction applies. At the beginning of the program, mul instructions are enabled.

For example:

xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))
This corrupted memory is similar to the example from before, but this time the mul(5,5) and mul(11,8) instructions are disabled because there is a don't() instruction before them. The other mul instructions function normally, including the one at the end that gets re-enabled by a do() instruction.

This time, the sum of the results is 48 (2*4 + 8*5).

Handle the new instructions; what do you get if you add up all of the results of just the enabled multiplications?
"""
from pathlib import Path
import re

def main():
    input_data = Path("input.txt").read_text()
    is_enabled = True
    total_sum = 0
    pattern = re.compile(r"mul\((\d{1,3}),(\d{1,3})\)")
    for i in range(len(input_data)):
        if is_enabled and input_data[i] == "m":
            matches = pattern.match(input_data[i:i+13])
            if matches:
                total_sum += int(matches.group(1)) * int(matches.group(2))
        if input_data[i:i+4] == "do()":
            is_enabled = True
            continue
        if input_data[i:i+7] == "don't()":
            is_enabled = False
            continue
    print(total_sum)



if __name__ == "__main__":
    main()