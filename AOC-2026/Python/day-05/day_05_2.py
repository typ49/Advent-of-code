from collections import deque


def apply_button(value: int, button: str, max_value: int = 9999) -> int:
    if not (button.startswith("[") and button.endswith("]")):
        raise ValueError(f"Format de bouton invalide : {button!r}")

    command = button[1:-1]

    if command.isnumeric():  # [A]
        nxt = int(command) if value == 0 else int(f"{value}{command}")
    elif command.startswith("*"):  # [*A]
        nxt = value * int(command[1:])
    elif command.startswith("/"):  # [/A]
        nxt = value // int(command[1:])
    elif "->" in command:  # [A->B]
        src, dst = command.split("->", 1)
        nxt = int(str(value).replace(src, dst))
    elif command == "oct":  # [oct]
        nxt = int(oct(value)[2:])
    elif command == "bksp":  # [bksp]
        nxt = value // 10
    else:
        raise ValueError(f"Commande non gérée : {button!r}")

    return nxt if 0 <= nxt <= max_value else value


def reachable_numbers(buttons, initial_value: int = 0, max_value: int = 9999) -> set[int]:
    visited = {initial_value}
    queue = deque([initial_value])

    while queue:
        current = queue.popleft()
        for button in buttons:
            nxt = apply_button(current, button, max_value=max_value)
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

    return visited


if __name__ == "__main__":
    test_buttons = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    test_reached = reachable_numbers(test_buttons)
    print("Test sum:", sum(test_reached))  # 35332647

    with open("./AOC-2026/Python/day-05/input.txt", "r", encoding="utf-8") as f:
        input_buttons = f.read().strip().split()

    input_reached = reachable_numbers(input_buttons)
    print("Input sum:", sum(input_reached))