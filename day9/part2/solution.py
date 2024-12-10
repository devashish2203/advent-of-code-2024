"""
--- Part Two ---
Upon completion, two things immediately become clear. First, the disk definitely has a lot more contiguous free space, just like the amphipod hoped. Second, the computer is running much more slowly! Maybe introducing all of that file system fragmentation was a bad idea?

The eager amphipod already has a new plan: rather than move individual blocks, he'd like to try compacting the files on his disk by moving whole files instead.

This time, attempt to move whole files to the leftmost span of free space blocks that could fit the file. Attempt to move each file exactly once in order of decreasing file ID number starting with the file with the highest file ID number. If there is no span of free space to the left of a file that is large enough to fit the file, the file does not move.

The first example from above now proceeds differently:

00...111...2...333.44.5555.6666.777.888899
0099.111...2...333.44.5555.6666.777.8888..
0099.1117772...333.44.5555.6666.....8888..
0099.111777244.333....5555.6666.....8888..
00992111777.44.333....5555.6666.....8888..
The process of updating the filesystem checksum is the same; now, this example's checksum would be 2858.

Start over, now compacting the amphipod's hard drive using this new method instead. What is the resulting filesystem checksum?
"""

from pathlib import Path
from helpers.helpers import time_it, debug


@time_it
def main(file: str, debug_flag: bool):
    debug(debug_flag, file)
    disk_map = parse_input(file)
    debug(debug_flag, f"Length of diskmap: {len(disk_map)}, Diskmap: {''.join(disk_map[:50])}")
    file_id_indexes, free_space_indexes, length_file_system = expand_disk_map(disk_map)
    compact_file_system(file_id_indexes, free_space_indexes)
    fs_repr = file_system_representation(file_id_indexes, free_space_indexes, length_file_system)
    debug(debug_flag, f"Length of Compacted FS: {len(fs_repr)} and Compacted FS: {fs_repr[:50]}")
    checksum = calculate_checksum(fs_repr)
    print(checksum)

def file_system_representation(file_id_indexes: list[tuple[int, int]], free_space_indexes: list[tuple[int, int]], length_file_system: int) -> list[str]:
    file_system = ["." for _ in range(length_file_system)]
    for file_id_index in file_id_indexes:
        for i in range(file_id_index[0], file_id_index[1]):
            file_system[i] = str(file_id_indexes.index(file_id_index))
    return file_system

def compact_file_system(file_id_indexes: list[tuple[int, int]], free_space_indexes: list[tuple[int, int]]):
    largest_free_space = max([free_space[1] - free_space[0] for free_space in free_space_indexes])
    for file_id in range(len(file_id_indexes) - 1, -1, -1):
        file_size = file_id_indexes[file_id][1] - file_id_indexes[file_id][0]
        file_moved = False
        if file_size <= largest_free_space:
            for index in range(len(free_space_indexes)):
                free_space_index = free_space_indexes[index]
                if file_id_indexes[file_id][0] <= free_space_index[0]:
                    break
                if free_space_index[1] - free_space_index[0] >= file_size:
                    debug(debug_flag, f"Moving file {file_id} to {free_space_index} at index {index} size {file_size}")
                    free_space_indexes[index] = (free_space_index[0] + file_size, free_space_index[1])
                    file_id_indexes[file_id] = (free_space_index[0], free_space_index[0] + file_size)
                    file_moved = True
                    break
        if not file_moved:
            debug(debug_flag, f"File {file_id} could not be moved size {file_size}")
            largest_free_space = file_size - 1

def calculate_checksum(compacted_file_system: list[str]) -> int:
    checksum = 0
    for i in range(len(compacted_file_system)):
        if compacted_file_system[i] != ".":
            # debug(debug_flag, f"{i} * {compacted_file_system[i]} = {i * int(compacted_file_system[i])}")
            checksum += i * int(compacted_file_system[i])
        # debug(debug_flag, checksum)
    debug(debug_flag, f"Final checksum {checksum}")
    return checksum

def expand_disk_map(disk_map: str):
    file_id_indexes: list[tuple[int, int]] = []
    free_space_indexes: list[tuple[int, int]] = []
    file_id = 0
    current_index = 0
    length_file_system = 0
    for i in range(len(disk_map)):
        list_to_append = None
        if i % 2 == 0:
            list_to_append = file_id_indexes
            file_id += 1
        else:
            list_to_append = free_space_indexes
        list_to_append.append((current_index, current_index + int(disk_map[i])))
        current_index = current_index + int(disk_map[i])
        length_file_system += int(disk_map[i])
    return file_id_indexes, free_space_indexes, length_file_system

def parse_input(file: str):
    return Path(file).read_text().strip()

if __name__ == "__main__":
    global debug_flag
    debug_flag = False
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input-full.txt", debug_flag)


# 97660742624 -> Too low
# 6467290479134 -> Correct
# 8664287909542 -> Too High