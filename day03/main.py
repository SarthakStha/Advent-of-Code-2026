TEST_FILEPATH: str = "./test_input.txt"
FINAL_FILEPATH: str = "./final_input.txt"


def get_grid(filepath: str) -> list[str]:
    with open(file=filepath, mode="r") as file:
        return [line.strip() for line in file]


def check_for_squares(grid: list[str], m: int, n: int, i: int, j: int) -> int:
    count: int = 0
    for x in range(i, m):
        for y in range(j + 1, n):
            if grid[x][y] == "#":
                # Simple square check if the square has not been rotated
                if x == i:
                    dist: int = y - j
                    if (
                        (x + dist < m)
                        and grid[x + dist][j] == "#"
                        and grid[x + dist][j + dist] == "#"
                    ):
                        count += 1
                else:
                    x_offset: int = x - i
                    y_offset: int = y - j
                    #print(((x, y), (i + y_offset, j - x_offset), (x + y_offset, y - x_offset)), x_offset, y_offset)
                    if (
                        (j - x_offset >= 0)
                        and (i + y_offset < m)
                        and grid[i + y_offset][j - x_offset] == "#"
                    ) and (
                        (y - x_offset >= 0)
                        and (x + y_offset < m)
                        and grid[x + y_offset][y - x_offset] == "#"
                    ):
                        #print("square")
                        count += 1
    return count


def main():
    input_grid: list[str] = get_grid(FINAL_FILEPATH)
    m, n = len(input_grid), len(input_grid[0])

    total_squares: int = 0
    for i in range(m):
        for j in range(n):
            if input_grid[i][j] == "#":
                #print("#", (i, j))
                total_squares += check_for_squares(input_grid, m, n, i, j)

    print(input_grid)
    print(f"Result: {total_squares}")


if __name__ == "__main__":
    main()
