from pathlib import Path
from collections import Counter

PRACTISE_FILE_PATH = Path("day1/day1_practise_input.txt")

REAL_FILE_PATH = Path("day1/day1_real_input.txt")


def read_input(file_name: str) -> Counter:
    with open(file_name) as raw_input:
        values = [int(line) for line in raw_input.readlines()]
    return Counter(values)


def get_largest_values(values_counter: Counter) -> int:
    ans = 1
    sorted_list = sorted([(value, key) for key, value in values_counter.items()])
    for _, key in sorted_list[::-1][:3]:
        ans *= key
    return ans


def get_smallest_values(values_counter: Counter) -> int:
    ans = 1
    sorted_list = sorted([(value, key) for key, value in values_counter.items()])
    for _, key in sorted_list[:3]:
        ans *= key
    return ans


if __name__ == "__main__":
    counter = read_input(PRACTISE_FILE_PATH)
    print(get_largest_values(counter))

    # PART 1
    counter = read_input(REAL_FILE_PATH)
    print(get_largest_values(counter))

    # PART 2
    counter = read_input(REAL_FILE_PATH)
    print(get_smallest_values(counter))
