from collections import deque

BASE_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

# (dr, dc, dir_char, opp_char)
DIRS = [
    (-1, 0, "N", "S"),
    (0, 1, "E", "O"),
    (1, 0, "S", "N"),
    (0, -1, "O", "E"),
]

ALL_SHAPES = {
    "|": frozenset({"N", "S"}),
    "-": frozenset({"E", "O"}),
    "F": frozenset({"S", "E"}),
    "7": frozenset({"S", "O"}),
    "L": frozenset({"N", "E"}),
    "J": frozenset({"N", "O"}),
}

SHAPES_BY_DIRS = {v: k for k, v in ALL_SHAPES.items()}


def parse_grid(puzzle_input: str) -> list[str]:
    return [line.rstrip("\r\n") for line in puzzle_input.splitlines() if line.strip()]


def solve_part2(puzzle_input: str) -> tuple[int, list[str]]:
    lines = parse_grid(puzzle_input)
    rows = len(lines)
    cols = len(lines[0]) if rows else 0
    n_cells = rows * cols

    is_trace = [False] * n_cells
    trace_indices: list[int] = []
    for idx in range(n_cells):
        r, c = divmod(idx, cols)
        if lines[r][c] != "#":
            is_trace[idx] = True
            trace_indices.append(idx)

    total_cells = len(trace_indices)
    if total_cells == 0:
        return 0, lines

    # Création des arêtes non orientées entre cases adjacentes toutes deux non '#'
    # edge_id -> (u, v, dir_from_u, dir_from_v)
    edges_uv: list[tuple[int, int, str, str]] = []
    cell_edges: list[list[tuple[int, str]]] = [[] for _ in range(n_cells)]
    edge_lookup: dict[tuple[int, int], int] = {}

    for u in trace_indices:
        r, c = divmod(u, cols)
        for dr, dc, d_char, opp_char in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                v = nr * cols + nc
                if is_trace[v]:
                    if (u, v) not in edge_lookup:
                        eid = len(edges_uv)
                        edges_uv.append((u, v, d_char, opp_char))
                        edge_lookup[(u, v)] = eid
                        edge_lookup[(v, u)] = eid
                    else:
                        eid = edge_lookup[(u, v)]
                    cell_edges[u].append((eid, d_char))

    # État des arêtes : -1 = inconnu, 0 = interdit, 1 = actif
    init_state = [-1] * len(edges_uv)

    def apply_assignment(
        state: list[int],
        queue: deque[int],
        eid: int,
        val: int,
    ) -> bool:
        cur = state[eid]
        if cur != -1:
            return cur == val

        # Si on active l'arête (u, v), vérifie qu'on ne ferme pas un cycle trop court
        if val == 1:
            u, v, _, _ = edges_uv[eid]
            # Vérifie si u et v sont déjà reliés par un chemin d'arêtes actives (val == 1)
            seen = {u}
            stack = [u]
            while stack:
                curr = stack.pop()
                if curr == v:
                    # Cycle détecté : valide uniquement s'il couvre toutes les cases trace
                    if len(seen) < total_cells:
                        return False
                    break
                for ceid, _ in cell_edges[curr]:
                    if state[ceid] == 1:
                        a, b, _, _ = edges_uv[ceid]
                        nxt = b if a == curr else a
                        if nxt not in seen:
                            seen.add(nxt)
                            stack.append(nxt)

        state[eid] = val
        queue.append(eid)
        return True

    def propagate_from_queue(state: list[int], queue: deque[int]) -> bool:
        while queue:
            eid = queue.popleft()
            u, v, _, _ = edges_uv[eid]
            for cell in (u, v):
                ones = 0
                unknowns: list[int] = []
                for ceid, _ in cell_edges[cell]:
                    s = state[ceid]
                    if s == 1:
                        ones += 1
                    elif s == -1:
                        unknowns.append(ceid)

                if ones > 2 or ones + len(unknowns) < 2:
                    return False

                if ones == 2 and unknowns:
                    for ueid in unknowns:
                        if not apply_assignment(state, queue, ueid, 0):
                            return False
                elif ones + len(unknowns) == 2 and unknowns:
                    for ueid in unknowns:
                        if not apply_assignment(state, queue, ueid, 1):
                            return False
        return True

    init_queue: deque[int] = deque()

    # Contraintes initiales des formes connues
    for u in trace_indices:
        r, c = divmod(u, cols)
        tile = lines[r][c]
        if tile in ALL_SHAPES:
            req_dirs = ALL_SHAPES[tile]
            if len(cell_edges[u]) < 2:
                raise ValueError(f"Forme impossible en ({r}, {c}) : {tile}")
            for eid, d_char in cell_edges[u]:
                target_val = 1 if d_char in req_dirs else 0
                if not apply_assignment(init_state, init_queue, eid, target_val):
                    raise ValueError(f"Contradiction initiale en ({r}, {c})")

    if not propagate_from_queue(init_state, init_queue):
        raise ValueError("Grille initiale contradictoire.")

    def is_complete_cycle(state: list[int]) -> bool:
        adj: list[list[int]] = [[] for _ in range(n_cells)]
        for eid, (u, v, _, _) in enumerate(edges_uv):
            if state[eid] == 1:
                adj[u].append(v)
                adj[v].append(u)

        for u in trace_indices:
            if len(adj[u]) != 2:
                return False

        start = trace_indices[0]
        visited = {start}
        q = deque([start])
        while q:
            curr = q.popleft()
            for nxt in adj[curr]:
                if nxt not in visited:
                    visited.add(nxt)
                    q.append(nxt)

        return len(visited) == total_cells

    def backtrack(state: list[int]) -> list[int] | None:
        # Trouve la case ayant le moins d'arêtes inconnues (MRV), avec au moins 1 inconnue
        best_cell = -1
        best_unknowns: list[int] = []
        best_ones = 0

        for u in trace_indices:
            ones = 0
            unknowns: list[int] = []
            for ceid, _ in cell_edges[u]:
                s = state[ceid]
                if s == 1:
                    ones += 1
                elif s == -1:
                    unknowns.append(ceid)
            if unknowns:
                if best_cell == -1 or len(unknowns) < len(best_unknowns):
                    best_cell = u
                    best_unknowns = unknowns
                    best_ones = ones
                    if len(best_unknowns) == 1:
                        break

        if best_cell == -1:
            return state if is_complete_cycle(state) else None

        chosen_eid = best_unknowns[0]
        # Priorise l'extension d'une piste déjà ouverte (1 connexion active)
        branch_order = (1, 0) if best_ones == 1 else (0, 1)

        for val in branch_order:
            next_state = state[:]
            q: deque[int] = deque()
            if apply_assignment(next_state, q, chosen_eid, val) and propagate_from_queue(
                next_state, q
            ):
                res = backtrack(next_state)
                if res is not None:
                    return res

        return None

    solved_state = backtrack(init_state)
    if solved_state is None:
        raise ValueError("Aucun cycle unique trouvé.")

    # Reconstruit les formes de chaque case
    active_dirs_per_cell: list[set[str]] = [set() for _ in range(n_cells)]
    for eid, (u, v, du, dv) in enumerate(edges_uv):
        if solved_state[eid] == 1:
            active_dirs_per_cell[u].add(du)
            active_dirs_per_cell[v].add(dv)

    out_lines = [list(row) for row in lines]
    total_time = 0

    for u in trace_indices:
        r, c = divmod(u, cols)
        shape = SHAPES_BY_DIRS[frozenset(active_dirs_per_cell[u])]
        out_lines[r][c] = shape
        total_time += BASE_TIMES[shape] * (1 + r + 1000 * c)

    return total_time, ["".join(row) for row in out_lines]


if __name__ == "__main__":
    sample_1_part2 = """\
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ"""
    print("Exemple 1 :", solve_part2(sample_1_part2)[0])  # 662985

    sample_2_part2 = """\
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
    print("Exemple 2 :", solve_part2(sample_2_part2)[0])  # 2663193

    with open("./AOC-2026/Python/day-09/input.txt") as f:
        input_data = f.read()

    total_time, final_board = solve_part2(input_data)
    print("Résultat partie 2 :", total_time)