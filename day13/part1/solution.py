"""
--- Day 13: Claw Contraption ---
Next up: the lobby of a resort on a tropical island. The Historians take a moment to admire the hexagonal floor tiles before spreading out.

Fortunately, it looks like the resort has a new arcade! Maybe you can win some prizes from the claw machines?

The claw machines here are a little unusual. Instead of a joystick or directional buttons to control the claw, these machines have two buttons labeled A and B. Worse, you can't just put in a token and play; it costs 3 tokens to push the A button and 1 token to push the B button.

With a little experimentation, you figure out that each machine's buttons are configured to move the claw a specific amount to the right (along the X axis) and a specific amount forward (along the Y axis) each time that button is pressed.

Each machine contains one prize; to win the prize, the claw must be positioned exactly above the prize on both the X and Y axes.

You wonder: what is the smallest number of tokens you would have to spend to win as many prizes as possible? You assemble a list of every machine's button behavior and prize location (your puzzle input). For example:

Button A: X+94, Y+34
Button B: X+22, Y+67
Prize: X=8400, Y=5400

Button A: X+26, Y+66
Button B: X+67, Y+21
Prize: X=12748, Y=12176

Button A: X+17, Y+86
Button B: X+84, Y+37
Prize: X=7870, Y=6450

Button A: X+69, Y+23
Button B: X+27, Y+71
Prize: X=18641, Y=10279
This list describes the button configuration and prize location of four different claw machines.

For now, consider just the first claw machine in the list:

Pushing the machine's A button would move the claw 94 units along the X axis and 34 units along the Y axis.
Pushing the B button would move the claw 22 units along the X axis and 67 units along the Y axis.
The prize is located at X=8400, Y=5400; this means that from the claw's initial position, it would need to move exactly 8400 units along the X axis and exactly 5400 units along the Y axis to be perfectly aligned with the prize in this machine.
The cheapest way to win the prize is by pushing the A button 80 times and the B button 40 times. This would line up the claw along the X axis (because 80*94 + 40*22 = 8400) and along the Y axis (because 80*34 + 40*67 = 5400). Doing this would cost 80*3 tokens for the A presses and 40*1 for the B presses, a total of 280 tokens.

For the second and fourth claw machines, there is no combination of A and B presses that will ever win a prize.

For the third claw machine, the cheapest way to win the prize is by pushing the A button 38 times and the B button 86 times. Doing this would cost a total of 200 tokens.

So, the most prizes you could possibly win is two; the minimum tokens you would have to spend to win all (two) prizes is 480.

You estimate that each button would need to be pressed no more than 100 times to win a prize. How else would someone be expected to play?

Figure out how to win as many prizes as possible. What is the fewest tokens you would have to spend to win all possible prizes?
"""

from pathlib import Path
import re
from helpers.helpers import time_it, debug


@time_it
def main(file: str, debug_flag: bool):
    debug(debug_flag, file)
    problems = parse_input(file)
    tokens_total = 0
    for problem in problems:
        debug(debug_flag, problem)
        solved, tokens = solve_problem(problem)
        debug(debug_flag, solved, tokens)
        tokens_total += tokens
    print(tokens_total)

def solve_problem(problem: tuple):
    button_a, button_b, prize = problem
    # debug(debug_flag, button_a, button_b, prize)
    a_count_x, b_count_x = get_button_count(int(button_a[0]), int(button_b[0]), int(prize[0]))

    if a_count_x is not None and b_count_x is not None and a_count_x * int(button_a[1]) + b_count_x * int(button_b[1]) == int(prize[1]):
        return True, (a_count_x)*3 + (b_count_x)
    return False, 0

def get_button_count(a_movement: int, b_movement: int, final_location: int):
    for b_count in range(100):
        a_count = (final_location - b_count * b_movement) / a_movement
        if a_count.is_integer() and 0 <= a_count <= 100:
            return a_count, b_count
    return None, None


def parse_input(file: str):
    problems = []
    button_ab_pattern = re.compile(r"Button [A|B]: X\+(\d+), Y\+(\d+)")
    prize_pattern = re.compile(r"Prize: X=(\d+), Y=(\d+)")
    button_a = None
    button_b = None
    for line in Path(file).read_text().splitlines():
        if "Button A" in line:
            button_a = button_ab_pattern.findall(line)
        elif "Button B" in line:
            button_b = button_ab_pattern.findall(line)
        elif "Prize" in line:
            prize = prize_pattern.findall(line)
            problems.append((button_a[0], button_b[0], prize[0]))
            button_a = None
            button_b = None

    # debug(debug_flag, problems)
    return problems

if __name__ == "__main__":
    global debug_flag
    debug_flag = True
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input-full.txt", debug_flag)