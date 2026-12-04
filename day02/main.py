TEST_FILEPATH: str = "./test_input.txt"
FINAL_FILEPATH: str = "./final_input.txt"

def get_file_input(file_path: str) -> str:
    with open(file_path, "r") as file:
        return file.read()

def optimize_input(inputs: str) -> list[str]:
    optimized_lookup: dict[str, int] = {"r": 1, "v": 2, "b": 3, "g": 4, "y": 5, "o": 6}
    return sorted(inputs, key= lambda x: optimized_lookup[x])


def main():
    # strip to remove the newline read() adds to indicate EOF.
    direction_inputs: str = get_file_input(FINAL_FILEPATH).strip("\n")
    pos_lookup: dict[str, int] = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

    optimized_direction_inputs = optimize_input(direction_inputs)
    print(optimized_direction_inputs)
    dist_travelled: int = 0
    src: str = "r"

    for dst in optimized_direction_inputs:
        if src == dst:
            dist_travelled += 6
        elif pos_lookup[src] < pos_lookup[dst]:
            dist_travelled += (pos_lookup[dst] - pos_lookup[src])
        else:
            dist_travelled += 6 - (pos_lookup[src] - pos_lookup[dst])

        src = dst

    print(f"Result: {dist_travelled}")



if __name__ == "__main__":
    main()
