EXTRA_OFFSET = 100_000_000_000_000


def build_step_lengths(seed_len: int, max_index: int) -> list[int]:
    """Calcule les longueurs cumulées après chaque étape N jusqu'à couvrir max_index."""
    lengths = [seed_len]
    step = 1
    while lengths[-1] <= max_index:
        lengths.append(lengths[-1] + step)
        step += 1
    return lengths


def char_at(pos: int, input_string: str, lengths: list[int]) -> str:
    """Retourne le caractère à l'indice 0-based `pos` sans matérialiser la chaîne."""
    # `lengths` contient [L_0, L_1, L_2, ...], où l'indice `step` correspond à l'étape N = step.
    for step in range(len(lengths) - 1, 0, -1):
        prev_len = lengths[step - 1]
        if pos >= prev_len:
            delta = pos - prev_len
            # À l'étape `step`, on inverse `step` caractères à partir de l'indice `step - 1`.
            pos = (2 * step - 2) - delta
    return input_string[pos]


def day_08_2(
    input_string: str,
    password_start: int,
    password_length: int,
    extra_offset: int = EXTRA_OFFSET,
) -> str:
    effective_start = password_start + extra_offset
    start_index = effective_start - 1
    end_index = start_index + password_length - 1

    lengths = build_step_lengths(len(input_string), end_index)
    return "".join(
        char_at(pos, input_string, lengths)
        for pos in range(start_index, end_index + 1)
    )


if __name__ == "__main__":
    with open("./AOC-2026/Python/day-08/input.txt", "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    input_string = lines[0]
    password_start = int(lines[1])
    password_length = int(lines[2])

    print(day_08_2(input_string, password_start, password_length))