import math
from collections import defaultdict


def parse_graph(lines):
    adj = defaultdict(set)
    for line in lines:
        line = line.strip()
        if not line or "-" not in line:
            continue
        src, targets = line.split("-", 1)
        src = src.strip()
        for t in targets.split(","):
            t = t.strip()
            if t:
                adj[src].add(t)
                adj[t].add(src)
    return adj


def solve_center(lines):
    adj = parse_graph(lines)
    n = len(adj)
    k = math.isqrt(n)
    if k * k != n:
        raise ValueError(f"Le nombre de nœuds ({n}) n'est pas un carré parfait.")

    corners = [node for node, neighbors in adj.items() if len(neighbors) == 2]
    if not corners:
        raise ValueError("Aucun coin de degré 2 trouvé.")

    # On teste chaque coin possible au cas où l'orientation change
    for start in corners:
        n1, n2 = list(adj[start])
        # Deux orientations possibles pour les deux premiers voisins du coin
        for first_right, first_down in ((n1, n2), (n2, n1)):
            grid = [[None] * k for _ in range(k)]
            placed = {}

            def place(r, c, node):
                if not (0 <= r < k and 0 <= c < k):
                    return False
                if grid[r][c] is not None and grid[r][c] != node:
                    return False
                if node in placed and placed[node] != (r, c):
                    return False
                grid[r][c] = node
                placed[node] = (r, c)
                return True

            place(0, 0, start)
            place(0, 1, first_right)
            place(1, 0, first_down)

            # Remplissage ligne par ligne / colonne par colonne
            # Règle clé : si (r, c) et (r, c-1) sont placés, la case (r, c+1)
            # est un voisin de (r, c) distinct de (r, c-1), (r-1, c) et (r+1, c).
            changed = True
            while len(placed) < n and changed:
                changed = False
                for r in range(k):
                    for c in range(k):
                        curr = grid[r][c]
                        if curr is None:
                            continue
                        # Voisins déjà connus autour de (r, c)
                        known_coords = [
                            (r - 1, c),
                            (r + 1, c),
                            (r, c - 1),
                            (r, c + 1),
                        ]
                        known_nodes = {
                            grid[nr][nc]
                            for nr, nc in known_coords
                            if 0 <= nr < k and 0 <= nc < k and grid[nr][nc] is not None
                        }
                        unknown_coords = [
                            (nr, nc)
                            for nr, nc in known_coords
                            if 0 <= nr < k and 0 <= nc < k and grid[nr][nc] is None
                        ]
                        remaining_neighbors = [
                            nb for nb in adj[curr] if nb not in known_nodes
                        ]

                        # Si le nombre de voisins restants correspond aux cases vides autour
                        if len(remaining_neighbors) == len(unknown_coords) and len(unknown_coords) > 0:
                            # Si une seule case vide et un seul voisin restant, placement direct
                            if len(unknown_coords) == 1:
                                nr, nc = unknown_coords[0]
                                if place(nr, nc, remaining_neighbors[0]):
                                    changed = True
                            else:
                                # Cas de deux cases vides : on peut distinguer grâce aux voisins
                                # partagés avec d'autres cases placées
                                for nr, nc in unknown_coords:
                                    candidates = []
                                    for nb in remaining_neighbors:
                                        # Vérifie si nb est cohérent avec les cases déjà placées autour de (nr, nc)
                                        ok = True
                                        for ar, ac in (
                                            (nr - 1, nc),
                                            (nr + 1, nc),
                                            (nr, nc - 1),
                                            (nr, nc + 1),
                                        ):
                                            if 0 <= ar < k and 0 <= ac < k and grid[ar][ac] is not None:
                                                if nb not in adj[grid[ar][ac]]:
                                                    ok = False
                                                    break
                                        if ok:
                                            candidates.append(nb)
                                    if len(candidates) == 1:
                                        if place(nr, nc, candidates[0]):
                                            remaining_neighbors.remove(candidates[0])
                                            changed = True

            if len(placed) == n:
                return grid, grid[k // 2][k // 2]

    raise ValueError("Impossible de reconstruire la grille de manière unique.")


example = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3""".splitlines()

grid, center = solve_center(example)
for row in grid:
    print(row)
print("Centre :", center)

with open("./AOC-2026/Python/day-06/input.txt", "r") as f:
    lines = f.readlines()

grid, center = solve_center(lines)
for row in grid:
    print(row)
print("Centre :", center)


def find_in_grid(grid, number):
    target = str(number)
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == target:
                return (r, c)
    return None


def rotate_cw(grid):
    # Rotation de 90° dans le sens horaire
    return [list(row) for row in zip(*grid[::-1])]


def flip_horizontal(grid):
    # Retournement gauche / droite
    return [list(reversed(row)) for row in grid]


def iter_orientations(grid):
    # 8 isométries : 4 rotations sans flip, puis 4 rotations avec flip horizontal
    for variant_name, base in (("normal", grid), ("flipped", flip_horizontal(grid))):
        curr = [list(row) for row in base]
        for rot in range(4):
            yield f"{variant_name}_rot{rot * 90}", curr
            curr = rotate_cw(curr)


def test_rotation(grid):
    targets = ("1", "2", "3", "2026")
    results = {}
    for name, oriented_grid in iter_orientations(grid):
        results[name] = {
            t: find_in_grid(oriented_grid, t)
            for t in targets
        }
    return results


print("Test rotation:")
rotation_results = test_rotation(grid)
for name, positions in rotation_results.items():
    print(f"{name}: {positions}")

def result_part_2(grid):
    anchors = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    rotations_data = test_rotation(grid)

    for name, pos_map in rotations_data.items():
        r1, c1 = pos_map["1"]
        r2, c2 = pos_map["2"]
        r3, c3 = pos_map["3"]
        r2026, c2026 = pos_map["2026"]

        # Décalage calculé à partir de l'ancre "1" -> (47, 30)
        dx = 47 - r1
        dy = 30 - c1

        coords = {
            "1": (r1 + dx, c1 + dy),
            "2": (r2 + dx, c2 + dy),
            "3": (r3 + dx, c3 + dy),
            "2026": (r2026 + dx, c2026 + dy),
        }

        is_valid = all(coords[k] == v for k, v in anchors.items())
        print(f"{name} (valide={is_valid}) : {coords}")

    print("rotation that matches the anchors:")
    for name, pos_map in rotations_data.items():
        r1, c1 = pos_map["1"]
        r2, c2 = pos_map["2"]
        r3, c3 = pos_map["3"]
        r2026, c2026 = pos_map["2026"]

        dx = 47 - r1
        dy = 30 - c1

        coords = {
            "1": (r1 + dx, c1 + dy),
            "2": (r2 + dx, c2 + dy),
            "3": (r3 + dx, c3 + dy),
            "2026": (r2026 + dx, c2026 + dy),
        }

        if all(coords[k] == v for k, v in anchors.items()):
            print(f"{name} : {coords}")


print("Résultat partie 2:")
result_part_2(grid)