import re


def solve_linear_system(
    equations: list[tuple[dict[str, float], float]],
    targets: list[str],
) -> dict[str, float]:
    variables: list[str] = []
    var_index: dict[str, int] = {}

    for coeffs, _ in equations:
        for var in coeffs:
            if var not in var_index:
                var_index[var] = len(variables)
                variables.append(var)

    n_vars = len(variables)
    matrix: list[list[float]] = []

    for coeffs, rhs in equations:
        row = [0.0] * (n_vars + 1)
        for var, val in coeffs.items():
            row[var_index[var]] += val
        row[n_vars] = rhs
        matrix.append(row)

    # Élimination de Gauss-Jordan avec pivot partiel
    n_rows = len(matrix)
    pivot_row = 0
    pivot_cols: dict[int, int] = {}
    eps = 1e-9

    for col in range(n_vars):
        best_row = None
        best_val = eps
        for r in range(pivot_row, n_rows):
            val = abs(matrix[r][col])
            if val > best_val:
                best_val = val
                best_row = r

        if best_row is None:
            continue

        matrix[pivot_row], matrix[best_row] = matrix[best_row], matrix[pivot_row]
        pivot_val = matrix[pivot_row][col]
        matrix[pivot_row] = [x / pivot_val for x in matrix[pivot_row]]

        for r in range(n_rows):
            if r != pivot_row and abs(matrix[r][col]) > eps:
                factor = matrix[r][col]
                matrix[r] = [
                    matrix[r][c] - factor * matrix[pivot_row][c]
                    for c in range(n_vars + 1)
                ]

        pivot_cols[col] = pivot_row
        pivot_row += 1
        if pivot_row == n_rows:
            break

    # Vérifie si chaque variable cible a une valeur unique déterminée
    results: dict[str, float] = {}
    for target in targets:
        if target not in var_index:
            raise KeyError(f"Variable absente des équations : {target!r}")
        col = var_index[target]
        if col not in pivot_cols:
            raise ValueError(f"Système sous-déterminé pour {target!r} (valeur non unique).")
        r = pivot_cols[col]
        # Vérifie qu'aucune autre variable non nulle n'apparaît sur la ligne du pivot
        has_free_var = any(
            c != col and abs(matrix[r][c]) > eps for c in range(n_vars)
        )
        if has_free_var:
            raise ValueError(f"Variable {target!r} dépend d'un paramètre libre.")
        results[target] = matrix[r][n_vars]

    return results


def solve_day07(lines: list[str], nodes: list[str]) -> dict[str, tuple[float, float]]:
    eq_x: list[tuple[dict[str, float], float]] = []
    eq_y: list[tuple[dict[str, float], float]] = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if m := re.fullmatch(r"([A-Z0-9_ -]+?) is at ([+-]?\d+),([+-]?\d+)", line):
            p, x_val, y_val = m.group(1).strip(), float(m.group(2)), float(m.group(3))
            eq_x.append(({p: 1.0}, x_val))
            eq_y.append(({p: 1.0}, y_val))

        elif m := re.fullmatch(r"([A-Z0-9_ -]+?) is ([+-]?\d+),([+-]?\d+) from ([A-Z0-9_ -]+)", line):
            p, dx, dy, s = m.group(1).strip(), float(m.group(2)), float(m.group(3)), m.group(4).strip()
            eq_x.append(({p: 1.0, s: -1.0}, dx))
            eq_y.append(({p: 1.0, s: -1.0}, dy))

        elif m := re.fullmatch(r"([A-Z0-9_ -]+?) is between ([A-Z0-9_ -]+?) and ([A-Z0-9_ -]+)", line):
            mid, a, b = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            # 2 * mid - a - b = 0
            eq_x.append(({mid: 2.0, a: -1.0, b: -1.0}, 0.0))
            eq_y.append(({mid: 2.0, a: -1.0, b: -1.0}, 0.0))

    solved_x = solve_linear_system(eq_x, nodes)
    solved_y = solve_linear_system(eq_y, nodes)

    return {node: (solved_x[node], solved_y[node]) for node in nodes}


def format_coord(val: float) -> int | float:
    return int(round(val)) if abs(val - round(val)) < 1e-9 else val


if __name__ == "__main__":
    with open("./AOC-2026/Python/day-07/input.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    coords = solve_day07(lines, ["WR", "C", "X"]) # because the line with X is WR is between C and X
    for name in ("WR", "C", "X"):
        x, y = coords[name]
        print(f"{name} : ({format_coord(x)}, {format_coord(y)})")