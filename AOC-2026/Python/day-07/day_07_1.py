import re

def solve_shovel(lines: list[str]) -> tuple[float, float]:
    rules: dict[str, tuple[str, ...]] = {}
    cache: dict[str, tuple[float, float]] = {}

    for line in lines:
        line = line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", line):
            name, x, y = m.group(1), int(m.group(2)), int(m.group(3))
            cache[name] = (float(x), float(y))
        elif m := re.fullmatch(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line):
            name, dx, dy, src = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            rules[name] = ("offset", src, dx, dy)
        elif m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
            name, a, b = m.group(1), m.group(2), m.group(3)
            rules[name] = ("between", a, b)

    def get_coord(node: str) -> tuple[float, float]:
        if node in cache:
            return cache[node]
        rule = rules[node]
        if rule[0] == "offset":
            _, src, dx, dy = rule
            sx, sy = get_coord(src)
            res = (sx + int(dx), sy + int(dy))
        else:
            _, a, b = rule
            ax, ay = get_coord(a)
            bx, by = get_coord(b)
            res = ((ax + bx) / 2, (ay + by) / 2)
        cache[node] = res
        return res

    return get_coord("SHOVEL")


if __name__ == "__main__":
    with open("./AOC-2026/Python/day-07/input.txt", "r") as f:
        lines = f.readlines()

    x, y = solve_shovel(lines)
    print(f"Coordonnées de la pelle : ({x}, {y})")