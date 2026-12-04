from pathlib import Path


PRACTISE_FILE_PATH = Path("day4/day4_practise_input.txt")

REAL_FILE_PATH = Path("day4/day4_real_input.txt")


class Barcode:
    def __init__(self, barcode_raw: str):
        self.barcode = barcode_raw
        self.unique_letters = set(barcode_raw) - {"?"}

    def is_this_index_possible(
        self, instruction_length: int, current_index: int
    ) -> str:
        indices = [
            i for i in range(current_index, len(self.barcode), instruction_length)
        ]
        possible_letters = [self.barcode[i] for i in indices if self.barcode[i] != "?"]
        return len(set(possible_letters)) <= 1

    def instruction_length_valid(self, instruction_length: int) -> bool:
        for i in range(instruction_length):
            if not self.is_this_index_possible(instruction_length, i):
                return False
        return True

    def find_shortest_instructions(self):
        barcode_length = len(self.barcode)
        if len(self.unique_letters) <= 1:
            return 1
        for instruction_length in range(len(self.unique_letters), barcode_length + 1):
            if self.instruction_length_valid(instruction_length):
                return instruction_length


def find_total_part_1(file_path: str) -> int:
    with open(file_path) as raw_input:
        barcodes = [line.strip() for line in raw_input.readlines()]
    total = 0
    for barcode in barcodes:
        barcode = Barcode(barcode)
        total += barcode.find_shortest_instructions()
    return total

def find_total_part_2(file_path: str) -> int:
    with open(file_path) as raw_input:
        barcode_raw = "".join([line.strip() for line in raw_input.readlines()])
    barcode = Barcode(barcode_raw)
    return barcode.find_shortest_instructions()


if __name__ == "__main__":

    # Part 1
    print(find_total_part_1(REAL_FILE_PATH))

    # Part 2
    print(find_total_part_2(REAL_FILE_PATH))
