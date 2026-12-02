from collections import Counter

test1 = "obbvb"     # distance : 16
test2 = "roygbv"    # distance : 11
test3 = "vbgyor"    # distance : 30
test4 = "vvvvvv"    # distance : 35


if __name__ == "__main__":
    with open("./AOC-2026/Python/day-02/input.txt", "r") as f:
        data = f.read().strip()

    def get_max_distance(data: str) -> int:
        program = Counter(map("roygbv".index, data))
        current = 0
        distance = 0

        distance += program.get(0, 0) * 6

        for next in range(5, 0, -1):
            if program.get(next, 0) >= 1:
                distance += (next - current) % 6 + (program[next] - 1) * 6
                current = next

        return distance

    print("Distance for test1:", get_max_distance(test1))  # 16
    print("Distance for test2:", get_max_distance(test2))  # 11
    print("Distance for test3:", get_max_distance(test3))  # 30
    print("Distance for test4:", get_max_distance(test4))  # 35
    print("Distance for data:", get_max_distance(data))