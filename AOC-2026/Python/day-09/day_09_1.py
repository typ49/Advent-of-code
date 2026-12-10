BASE_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

# Directions : (dr, dc, nom, direction_opposee)
DIRS = {
    "N": (-1, 0, "S"),
    "S": (1, 0, "N"),
    "E": (0, 1, "O"),
    "O": (0, -1, "E"),
}

CONNECTIONS = {
    "|": {"N", "S"},
    "-": {"E", "O"},
    "F": {"S", "E"},
    "7": {"S", "O"},
    "L": {"N", "E"},
    "J": {"N", "O"},
}


def resolve_board(lines: list[str]) -> list[list[str]]:
    grid = [list(line.strip()) for line in lines if line.strip()]
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue

                candidates = []
                for shape, shape_dirs in CONNECTIONS.items():
                    valid = True
                    for d, (dr, dc, opp) in DIRS.items():
                        nr, nc = r + dr, c + dc
                        wants_conn = d in shape_dirs

                        if not (0 <= nr < rows and 0 <= nc < cols):
                            # Hors de la grille : impossible de connecter
                            if wants_conn:
                                valid = False
                                break
                            continue

                        neighbor = grid[nr][nc]
                        if neighbor == "#":
                            if wants_conn:
                                valid = False
                                break
                        elif neighbor == ".":
                            # Peut se connecter ou non selon d'autres contraintes
                            continue
                        else:
                            neighbor_has_opp = opp in CONNECTIONS[neighbor]
                            if wants_conn and not neighbor_has_opp:
                                valid = False
                                break
                            if not wants_conn and neighbor_has_opp:
                                valid = False
                                break

                    if valid:
                        candidates.append(shape)

                if len(candidates) == 1:
                    grid[r][c] = candidates[0]
                    changed = True

    return grid


def total_print_time(grid: list[list[str]]) -> int:
    total = 0
    for r, row in enumerate(grid):
        for c, tile in enumerate(row):
            if tile in BASE_TIMES:
                factor = 1 + r + 1000 * c
                total += BASE_TIMES[tile] * factor
    return total


def solve(puzzle_input: str) -> tuple[int, list[str]]:
    resolved = resolve_board(puzzle_input.splitlines())
    return total_print_time(resolved), ["".join(row) for row in resolved]


if __name__ == "__main__":
    sample_2 = """\
F-7
|#|
L-J"""
    time_2, _ = solve(sample_2)
    print("Petit exemple :", time_2)  # Attendu : 50104

    sample_3 = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""
    time_3, board_3 = solve(sample_3)
    print("Grand exemple :", time_3)  # Attendu : 1853455
    print("\n".join(board_3))


with open ("./AOC-2026/Python/day-09/input.txt") as f:
    input = f.read()
time, board = solve(input)
print("Résultat :", time)