"""
--- Part Two ---
The engineers seem concerned; the total calibration result you gave them is nowhere close to being within safety tolerances. Just then, you spot your mistake: some well-hidden elephants are holding a third type of operator.

The concatenation operator (||) combines the digits from its left and right inputs into a single number. For example, 12 || 345 would become 12345. All operators are still evaluated left-to-right.

Now, apart from the three equations that could be made true using only addition and multiplication, the above example has three more equations that can be made true by inserting operators:

156: 15 6 can be made true through a single concatenation: 15 || 6 = 156.
7290: 6 8 6 15 can be made true using 6 * 8 || 6 * 15.
192: 17 8 14 can be made true using 17 || 8 + 14.
Adding up all six test values (the three that could be made before using only + and * plus the new three that can now be made by also using ||) produces the new total calibration result of 11387.

Using your new knowledge of elephant hiding spots, determine which equations could possibly be true. What is their total calibration result?
"""

from pathlib import Path

from helpers.helpers import debug, time_it

@time_it
def main(file: str):
    #print(inputs)
    total_sum = 0
    valid_equations = 0
    for line in Path(file).read_text().splitlines():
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
    equation3 = False
    for index, number in enumerate(numbers[::-1]):
        debug(" "*indentation, "Subtracting", number, "from", result)
        new_numbers = numbers[:-1*(index+1)]
        new_result = result - number
        operation = "-"
        equation1 = check_equation(numbers[:-1*(index+1)], new_result, operation, indentation+1)
        debug(" "*indentation, "B", equation1, new_result, numbers[:-1*(index+1)])
        if equation1:
            return True
        if result % number == 0:
            debug(" "*indentation, "Dividing", number, "from", result)
            operation = "/"
            new_result = result // number
            equation2 = check_equation(new_numbers, new_result, operation, indentation+1)
            debug(" "*indentation, "C", equation2, new_result, new_numbers)
            if equation2:
                return True
        if str(result).endswith(str(number)):
            debug(" "*indentation, "Concatenating", number, "to", result)
            operation = "||"
            new_result = str(result)[:-1*len(str(number))]
            if new_numbers and not new_result:
                return False
            elif not new_result and not new_numbers:
                return True
            equation3 = check_equation(new_numbers, int(new_result), operation, indentation+1)
            debug(" "*indentation, "F", equation3, new_result, new_numbers)
            if equation3:
                return True
        else:
            break
    debug(" "*indentation, "E", False, result, numbers)
    return False


def parse_input(equation: str) -> tuple[int, list[int]]:
    parts = equation.split(":")
    numbers = list(map(int, parts[1].split()))
    return int(parts[0]), numbers
if __name__ == "__main__":
    cwd = Path(__file__).parent
    main(cwd.as_posix()+"/input-full.txt")
