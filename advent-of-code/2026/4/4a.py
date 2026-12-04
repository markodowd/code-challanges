def read_file() -> list[str]:
    file_path = "input.txt"

    with open(file_path, "r") as file:
        lines = file.read().splitlines()

        return lines


def calculate_optimal_instructions(barcode: str) -> int:
    n = len(barcode)

    for p in range(1, n + 1):
        valid = True

        for r in range(p):
            seen_char = None

            for i in range(r, n, p):
                char = barcode[i]

                if char != "?":
                    if seen_char is None:
                        seen_char = char
                    elif seen_char != char:
                        valid = False
                        break

            if not valid:
                break

        if valid:
            return p

    return n


def main() -> None:
    total_instructions = 0

    barcodes = read_file()

    for barcode in barcodes:
        total_instructions += calculate_optimal_instructions(barcode)

    print(total_instructions)


if __name__ == "__main__":
    main()
