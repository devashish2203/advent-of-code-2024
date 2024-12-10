"""
"""

from pathlib import Path
from helpers.helpers import time_it, debug


@time_it
def main(file: str, debug_flag: bool):
    debug(debug_flag, file)
    pass

def parse_input(file: str):
    pass

if __name__ == "__main__":
    global debug_flag
    debug_flag = True
    cwd = Path(__file__).parent.as_posix()
    main(cwd + "/input.txt", debug_flag)