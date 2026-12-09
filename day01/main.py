import heapq
from collections import defaultdict

TEST_FILEPATH = "./test_input.txt"
FINAL_FILEPATH = "./final_input.txt"

def get_num_list() -> list[int]:
    num_list: list[int] = []
    with open(FINAL_FILEPATH, "r") as file:
        for line in file:
            num_list.append(int(line))
    return num_list

def get_top_three(freq_map: dict[int, int], reverse: bool):
    base: int = -1 if reverse else 1
    pq: list[tuple[int, int]] = []
    heapq.heapify(pq)

    for key, count in  freq_map.items():
        heapq.heappush(pq, (count * base, key))
        if len(pq) > 3:
            heapq.heappop(pq)

    res: int = 1
    for _, val in pq:
        res *= val

    print(pq)
    print(f"result: {res}")


def main():
    nums: list[int] = get_num_list()
    freq_map: dict[int, int] = defaultdict(int)

    for num in nums:
        freq_map[num] += 1

    get_top_three(freq_map, False)

if __name__ == "__main__":
    main()
