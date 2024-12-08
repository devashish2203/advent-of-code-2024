"""
"""

from pathlib import Path
from helpers.helpers import time_it, debug


@time_it
def main(file: str, debug_flag: bool):
    debug(file, debug_flag)
    pass

def parse_input(file: str):
    pass

if __name__ == "__main__":
    debug_flag = True
    cwd = Path(__file__).parent.parent.as_posix()
    main(cwd + "/input.txt", debug_flag)