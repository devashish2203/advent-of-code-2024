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
    expanded_file_system, max_file_id = expand_disk_map(disk_map)
    compacted_file_system = compact_file_system(expanded_file_system, disk_map, max_file_id)
    checksum = calculate_checksum(compacted_file_system)
    print(checksum)


def compact_file_system(expanded_file_system: list[str], disk_map: str, max_file_id: int) -> list[str]:
    compact_file_system = expanded_file_system.copy()
    last_block = len(expanded_file_system) - 1
    filled_slots: list[int] = []
    current_index = 0
    disk_map_list = list(disk_map)
    while current_index < last_block:
            while compact_file_system[current_index] != ".":
                current_index += 1
            file_id_move = expanded_file_system[last_block]
            if int(file_id_move) > max_file_id:
                print("No more files to move")
                break
            file_size_to_move = _get_file_size_to_move(expanded_file_system, last_block)
            free_slot_index = _find_index_to_move_to(disk_map_list, filled_slots, file_size_to_move)
            max_file_id -= 1
            if free_slot_index != -1:
                for i in range(file_size_to_move):
                    compact_file_system[free_slot_index + i] = file_id_move
                    compact_file_system[last_block - i] = "."
            while expanded_file_system[last_block] == file_id_move or expanded_file_system[last_block] == ".":
                last_block -= 1

    debug(debug_flag, f"Length of Compacted FS: {len(compact_file_system)} and Compacted FS: {''.join(compact_file_system[:50])}")
    return compact_file_system

def _get_file_size_to_move(expanded_file_system: list[str], last_block: int) -> int:
    file_size_to_move = 0
    current_file_id = expanded_file_system[last_block]
    while expanded_file_system[last_block] == current_file_id and last_block >= 0:
        file_size_to_move += 1
        last_block -= 1
    debug(debug_flag, f"File size to move: {file_size_to_move} for file {current_file_id}")
    return file_size_to_move

def _find_index_to_move_to(disk_map_list: list[str], filled_slots: list[int], file_size_to_move: int):
    space_found_at_index = 0
    for i in range(len(disk_map_list)):
        continous_slots = int(disk_map_list[i])
        if i in filled_slots:
            continue
        if i%2 != 0:
            if continous_slots >= file_size_to_move:
                disk_map_list[i] = str(continous_slots - file_size_to_move)
                disk_map_list[i-1] = str(int(disk_map_list[i-1]) + file_size_to_move)
                return space_found_at_index
        space_found_at_index += continous_slots
    return -1

def calculate_checksum(compacted_file_system: list[str]) -> int:
    checksum = 0
    for i in range(len(compacted_file_system)):
        if compacted_file_system[i] != ".":
            # debug(debug_flag, f"{i} * {compacted_file_system[i]} = {i * int(compacted_file_system[i])}")
            checksum += i * int(compacted_file_system[i])
        # debug(debug_flag, checksum)
    debug(debug_flag, f"Final checksum {checksum}")
    return checksum

def expand_disk_map(disk_map: str) -> tuple[list[str], int]:
    expanded_disk_map = []
    file_id = 0
    for i in range(len(disk_map)):
        if i % 2 == 0:
            expanded_disk_map.extend([str(file_id)] * int(disk_map[i]))
            file_id += 1
        else:
            expanded_disk_map += "." * int(disk_map[i])
    debug(debug_flag, f"Length of expanded_disk_map {len(expanded_disk_map)} and expanded_disk_map: {''.join(expanded_disk_map[:50])}")
    return expanded_disk_map, file_id-1

def parse_input(file: str):
    return Path(file).read_text().strip()

if __name__ == "__main__":
    global debug_flag
    debug_flag = False
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input-full.txt", debug_flag)