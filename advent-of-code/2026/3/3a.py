def read_file() -> list[str]:
    file_path = "input.txt"

    with open(file_path, "r") as file:
        lines = file.read().splitlines()

        return lines


def count_squares(grid) -> int:
    row_len = len(grid)
    col_len = len(grid[0])
    count = 0

    for row in range(row_len):
        for col in range(col_len):
            if grid[row][col] != "#":
                continue

            max_s = min(row_len - 1 - row, col_len - 1 - col)

            for s in range(1, max_s + 1):
                if (
                    grid[row][col + s] == "#"
                    and grid[row + s][col] == "#"
                    and grid[row + s][col + s] == "#"
                ):
                    count += 1

    return count


def main() -> None:
    grid = read_file()

    count = count_squares(grid)

    print(count)


if __name__ == "__main__":
    main()
