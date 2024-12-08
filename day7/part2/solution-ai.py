from itertools import product
from pathlib import Path

def evaluate_expression(numbers, operators):
    result = numbers[0]
    for num, op in zip(numbers[1:], operators):
        if op == '+':
            result += num
        elif op == '*':
            result *= num
        elif op == '|':
            result = int(str(result) + str(num))
    return result

def check_equations(equations):
    valid_count = 0
    total_sum = 0
    for equation in equations:
        target, numbers = equation.split(':')
        target = int(target.strip())
        numbers = list(map(int, numbers.strip().split()))

        # Generate all possible operator combinations
        operator_combinations = product('+*|', repeat=len(numbers) - 1)

        for operators in operator_combinations:
            if evaluate_expression(numbers, operators) == target:
                print(equation)
                valid_count += 1
                total_sum += target
                break  # If we find one valid operator combination, stop checking further
    print(valid_count)
    return total_sum

# Example input
equations = Path("input-full.txt").read_text().splitlines()

# Get the number of valid equations
print(check_equations(equations))
