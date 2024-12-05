"""
--- Part Two ---
While the Elves get to work printing the correctly-ordered updates, you have a little time to fix the rest of them.

For each of the incorrectly-ordered updates, use the page ordering rules to put the page numbers in the right order. For the above example, here are the three incorrectly-ordered updates and their correct orderings:

75,97,47,61,53 becomes 97,75,47,61,53.
61,13,29 becomes 61,29,13.
97,13,75,29,47 becomes 97,75,47,29,13.
After taking only the incorrectly-ordered updates and ordering them correctly, their middle page numbers are 47, 29, and 47. Adding these together produces 123.

Find the updates which are not in the correct order. What do you get if you add up the middle page numbers after correctly ordering just those updates?
"""

def main():
    rules, updates = parse_input()
    page_dependency_map = create_page_dependency_map(rules)

    #print(page_dependency_map)
    total_mids = 0
    for update in updates:
        if len(update)%2 == 0:
            raise ValueError("Updates length must be odd")
        if not check_ordering(update, page_dependency_map):
            fixed_update = fix_ordering(update, page_dependency_map)
            # print(fixed_update)
            mid_value = fixed_update[len(fixed_update)//2]
            total_mids += int(mid_value)

    print(total_mids)


def fix_ordering(update, page_dependency_map):
    """
    Sort the given updates using bubble sort
    """
    n = len(update)
    for i in range(n):
        for j in range(0, n-i-1):
            # update[j] < update[j+1]
            if compare(update[j], update[j+1], page_dependency_map):
                update[j], update[j+1] = update[j+1], update[j]
    return update


def compare(element1, element2, page_dependency_map):
    """
    Compare two elements based on the page_dependency_map
    """
    if element1 in page_dependency_map:
        if element2 in page_dependency_map[element1]:
            return False
    return True

def check_ordering(update, page_dependency_map):
        in_order = True
        for page_index in range(len(update)-1, -1, -1):
            page = update[page_index]
            if page in page_dependency_map:
                for index in range(page_index):
                    if update[index] in page_dependency_map[page]:
                        in_order = False
                        break
        # print(update, in_order)
        return in_order

def create_page_dependency_map(rules):
    page_dependency_map = {}
    for rule in rules:
        page1, page2 = rule.split("|")
        if page1 not in page_dependency_map:
            page_dependency_map[page1] = []
        page_dependency_map[page1].append(page2)
        if page2 not in page_dependency_map:
            page_dependency_map[page2] = []
    return page_dependency_map


def parse_input():
    rules = []
    updates = []
    with open("input-full.txt") as f:
        lines = f.read().splitlines()
        for line in lines:
            if len(line) == 0:
                continue
            if "|" in line:
                rules.append(line)
            else:
                updates.append(line.split(","))
    #print(rules, updates)
    return rules, updates
if __name__ == "__main__":
    main()