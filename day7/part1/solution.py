"""
--- Day 7: Bridge Repair ---
The Historians take you to a familiar rope bridge over a river in the middle of a jungle. The Chief isn't on this side of the bridge, though; maybe he's on the other side?

When you go to cross the bridge, you notice a group of engineers trying to repair it. (Apparently, it breaks pretty frequently.) You won't be able to cross until it's fixed.

You ask how long it'll take; the engineers tell you that it only needs final calibrations, but some young elephants were playing nearby and stole all the operators from their calibration equations! They could finish the calibrations if only someone could determine which test values could possibly be produced by placing any combination of operators into their calibration equations (your puzzle input).

For example:

190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20
Each line represents a single equation. The test value appears before the colon on each line; it is your job to determine whether the remaining numbers can be combined with operators to produce the test value.

Operators are always evaluated left-to-right, not according to precedence rules. Furthermore, numbers in the equations cannot be rearranged. Glancing into the jungle, you can see elephants holding two different types of operators: add (+) and multiply (*).

Only three of the above equations can be made true by inserting operators:

190: 10 19 has only one position that accepts an operator: between 10 and 19. Choosing + would give 29, but choosing * would give the test value (10 * 19 = 190).
3267: 81 40 27 has two positions for operators. Of the four possible configurations of the operators, two cause the right side to match the test value: 81 + 40 * 27 and 81 * 40 + 27 both equal 3267 (when evaluated left-to-right)!
292: 11 6 16 20 can be solved in exactly one way: 11 + 6 * 16 + 20.
The engineers just need the total calibration result, which is the sum of the test values from just the equations that could possibly be true. In the above example, the sum of the test values for the three equations listed above is 3749.

Determine which equations could possibly be true. What is their total calibration result?
"""

from pathlib import Path


def main():
    #print(inputs)
    total_sum = 0
    valid_equations = 0
    for line in Path("input-full.txt").read_text().splitlines():
        result, numbers = parse_input(line)
        indentation = 0
        if check_equation(numbers, result, "", indentation):
            total_sum += result
            valid_equations+=1
            print(f"{result}: {' '.join(map(str, numbers))}")

    print(valid_equations)
    print(total_sum)


def check_equation(numbers: list[int], result, operation, indentation) -> bool:
    debug(" "*indentation, result, numbers)
    if result < 0 or (result == 1 or result == 0) and len(numbers)>1:
        return False
    if not numbers:
        if (operation == "/" and result == 1) or operation == "-" and result == 0:
            debug(" "*indentation, "operation", True, result, numbers)
            return True

    equation1 = False
    equation2 = False
    for index, number in enumerate(numbers[::-1]):
        debug(" "*indentation, "Subtracting", number, "from", result)
        new_result = result - number
        operation = "-"
        equation1 = check_equation(numbers[:-1*(index+1)], new_result, operation, indentation+1)
        debug(" "*indentation, "B", equation1, new_result, numbers[:-1*(index+1)])
        if result % number == 0:
            debug(" "*indentation, "Dividing", number, "from", result)
            operation = "/"
            new_result = result // number
            equation2 = check_equation(numbers[:-1*(index+1)], new_result, operation, indentation+1)
            debug(" "*indentation, "C", equation2, new_result, numbers[:-1*(index+1)])
        if equation1 or equation2:
            debug(" "*indentation, "D", True, result, numbers)
            return True
        else:
            break
    debug(" "*indentation, "E", False, result, numbers)
    return False

def debug(*args):
    pass
    print(*args)

def parse_input(equation: str) -> tuple[int, list[int]]:
    parts = equation.split(":")
    numbers = list(map(int, parts[1].split()))
    return int(parts[0]), numbers
if __name__ == "__main__":
    main()




# 303766880455 -> Too Low
# 303766882693
# 303766880536 - Correct
