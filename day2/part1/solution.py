"""
--- Part Two ---
The engineers are surprised by the low number of safe reports until they realize they forgot to tell you about the Problem Dampener.

The Problem Dampener is a reactor-mounted module that lets the reactor safety systems tolerate a single bad level in what would otherwise be a safe report. It's like the bad level never happened!

Now, the same rules apply as before, except if removing a single level from an unsafe report would make it safe, the report instead counts as safe.

More of the above example's reports are now safe:

7 6 4 2 1: Safe without removing any level.
1 2 7 8 9: Unsafe regardless of which level is removed.
9 7 6 2 1: Unsafe regardless of which level is removed.
1 3 2 4 5: Safe by removing the second level, 3.
8 6 4 4 1: Safe by removing the third level, 4.
1 3 6 7 9: Safe without removing any level.
Thanks to the Problem Dampener, 4 reports are actually safe!

Update your analysis by handling situations where the Problem Dampener can remove a single level from unsafe reports. How many reports are now safe?
"""


def main():
    records = parse_input()
    safe_records = 0
    for record in records:
        if is_safe_report_with_dampener(record):
            safe_records += 1
    print(safe_records)

def is_safe_report_with_dampener(levels: list[int]) -> bool:
    levels_diff = []
    anomalous_levels = 0
    total_diff = 0
    is_safe_report = True
    for i in range(1, len(levels)):
        diff = levels[i] - levels[i-1]
        levels_diff.append(diff)
        if abs(total_diff + diff) > abs(total_diff) and (diff in range(1, 4) or diff in range(-3, 0)):
                total_diff += diff
        else:
            anomalous_levels += 1
        if anomalous_levels > 1:
            is_safe_report = False
            break
    print(levels, is_safe_report, levels_diff, anomalous_levels)
    return is_safe_report


def parse_input():
    records: list[list[int]] = []
    with open("input.txt") as f:
        lines = f.read().splitlines()
        for line in lines:
            records.append(list(map(int, line.split())))
    print(records)

    return records




if __name__ == "__main__":
    main()