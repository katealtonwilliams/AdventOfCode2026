from pathlib import Path
import numpy as np


PRACTISE_FILE_PATH = Path("day3/day3_practise_input.txt")

REAL_FILE_PATH = Path("day3/day3_real_input.txt")


def read_in_input(file_path: str) -> np.ndarray:
    final_array = []
    with open(file_path) as raw:
        for line in raw.readlines():
            final_array.append([char for char in line.strip()])
    return np.array(final_array)


class GridSystem:
    def __init__(self, grid: np.ndarray):
        self.grid = grid
        self.max_row = self.grid.shape[0] - 1
        self.max_col = self.grid.shape[1] - 1
        self.all_trees = None
        self.possible_squares = []
        self.seen_trees = set()

    def find_all_trees(self):
        raw_row, raw_col = np.where(self.grid == "#")
        self.all_trees = [(x, y) for x, y in zip(raw_row, raw_col)]

    def is_valid_tree(self, tree: tuple[int, int], current_square: list[tuple[int, int]] = []) -> bool:
        row, col = tree
        if col < 0 or row < 0:
            return False
        if col > self.max_col or row > self.max_col:
            return False
        if tree in current_square:
            return False
        if tree not in self.all_trees:
            return False
        if tree in self.seen_trees:
            return False
        return True

    def find_all_squares_for_a_tree_p1(self, start_tree: tuple[np.int64, np.int64]):
        start_row_index = start_tree[0]
        start_col_index = start_tree[1]
        horizontal_trees = [
            tree
            for tree in self.all_trees
            if tree[0] == start_row_index
            and tree[1] != start_col_index
            and tree not in self.seen_trees
        ]
        for horizontal_tree in horizontal_trees:
            _, horizontal_col_index = horizontal_tree
            side_length = horizontal_col_index - start_col_index
            vertical_tree = (start_row_index + side_length, horizontal_col_index)
            if self.is_valid_tree(vertical_tree) and self.is_valid_tree(
                final_tree := (vertical_tree[0], start_col_index)
            ):
                self.possible_squares.append(
                    [start_tree, horizontal_tree, vertical_tree, final_tree]
                )
        self.seen_trees.add(start_tree)

    
    def find_all_squares_p1(self):
        self.find_all_trees()
        for tree in self.all_trees:
            self.find_all_squares_for_a_tree_p1(tree)
        return len(self.possible_squares)

    def find_all_squares_for_a_tree_p2(
        self, start_tree: tuple[int, int], max_distance
    ) -> list[tuple[int, int]]:
        start_row, start_col = start_tree
        for i in range(max_distance):
            possible_square = [start_tree]
            row_add = i
            col_add = max_distance - i
            second_tree = (start_row + row_add, start_col + col_add)
            if self.is_valid_tree(second_tree):
                possible_square.append(second_tree)
                third_tree = (second_tree[0] + col_add, second_tree[1] - row_add)
                if self.is_valid_tree(third_tree):
                    possible_square.append(third_tree)
                    fourth_tree = (third_tree[0] - row_add, third_tree[1] - col_add)
                    if self.is_valid_tree(fourth_tree):
                        possible_square.append(fourth_tree)
                        self.possible_squares.append(possible_square)

    def find_all_squares_p2(self):
        self.find_all_trees()
        for tree in self.all_trees:
            for distance in range(self.max_col+1):
                self.find_all_squares_for_a_tree_p2(tree, distance)
            self.seen_trees.add(tree)
            print(len(self.seen_trees))
        return len(self.possible_squares)



if __name__ == "__main__":
    # Part 1

    grid = GridSystem(grid=read_in_input(REAL_FILE_PATH))
    print(grid.find_all_squares_p1())

    # Part 2

    grid = GridSystem(grid=read_in_input(REAL_FILE_PATH))
    print(grid.find_all_squares_p2())

