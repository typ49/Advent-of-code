def reverse_string(s: str) -> str:
    return s[::-1]


def get_sequence(s: str, offset: int, length: int) -> str:
    return s[offset : offset + length]


def day_08_1(input_string: str, password_start: int, password_length: int) -> str:
    length = 1
    max_length = password_start + password_length - 1
    password = input_string

    while len(password) < max_length:
        offset = length - 1
        sequence = get_sequence(password, offset, length)
        password = password + reverse_string(sequence)
        length += 1

    start_index = password_start - 1
    return password[start_index : start_index + password_length]


if __name__ == "__main__":
    with open("./AOC-2026/Python/day-08/input.txt", "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    input_string = lines[0]
    password_start = int(lines[1])
    password_length = int(lines[2])

    print(day_08_1(input_string, password_start, password_length))