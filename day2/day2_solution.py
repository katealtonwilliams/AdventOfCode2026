from collections import Counter
import copy
from pathlib import Path

PRACTISE_FILE_PATH = Path("day2/day2_practise_input.txt")

REAL_FILE_PATH = Path("day2/day2_real_input.txt")

RAINBOW_PATTERN = "roygbv"


def read_input(path: str) -> str:
    with open(path) as raw_string:
        return raw_string.readline()


def find_distance(start: str, end: str) -> int:
    start_index = RAINBOW_PATTERN.index(start)
    end_index = RAINBOW_PATTERN.index(end)
    if start_index < end_index:
        return end_index - start_index
    if start_index == end_index:
        return len(RAINBOW_PATTERN)
    if end_index < start_index:
        return (end_index + len(RAINBOW_PATTERN)) - start_index


def find_total_distance(instructions: str) -> int:
    full_instructions = "r" + instructions
    instruction_pairs = [
        (full_instructions[i], full_instructions[i + 1])
        for i in range(len(full_instructions) - 1)
    ]
    ans = 0
    for start, end in instruction_pairs:
        # print(f"{start=}")
        # print(f"{end=}")
        # print(f"{find_distance(start, end)=}")
        ans += find_distance(start, end)
    return ans


def get_ordered_list_for_letter(letter: str) -> str:
    base_list = RAINBOW_PATTERN[::-1]
    letter_index = base_list.index(letter)
    return base_list[letter_index:] + base_list[0:letter_index]


def find_largest_distance_letter(start_letter: str, remaining: str) -> str:
    ordered_list = get_ordered_list_for_letter(start_letter)
    for letter in ordered_list:
        if letter in remaining:
            return letter


def find_rearranged_list(instructions: str) -> int:
    current_letter = "r"
    remaining_instructions = copy.deepcopy(instructions)
    final_sequence = ""
    ans = 0
    while len(remaining_instructions) > 0:
        next_letter = find_largest_distance_letter(
            current_letter, remaining_instructions
        )
        ans += find_distance(current_letter, next_letter)
        final_sequence += next_letter
        next_letter_index = remaining_instructions.index(next_letter)
        remaining_instructions = (
            remaining_instructions[:next_letter_index]
            + remaining_instructions[next_letter_index + 1 :]
        )
        current_letter = next_letter
    return final_sequence, ans


if __name__ == "__main__":
    # PART 1
    full_input = read_input(REAL_FILE_PATH)
    print(find_total_distance(full_input))

    # PART 2
    print(find_rearranged_list("vrvbvg"))
    print(find_rearranged_list(full_input))
