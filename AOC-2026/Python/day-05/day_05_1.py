from itertools import product


def process_buttons(buttons, initial_value=0):
    value = initial_value
    for button in buttons:
        if not (button.startswith("[") and button.endswith("]")):
            raise ValueError(f"Format de bouton invalide : {button!r}")

        command = button[1:-1]

        if command.isnumeric():  # [A]
            value = int(command) if value == 0 else int(f"{value}{command}")

        elif command.startswith("*"):  # [*A]
            value *= int(command[1:])

        elif command.startswith("/"):  # [/A]
            value //= int(command[1:])

        elif "->" in command:  # [A->B]
            src, dst = command.split("->", 1)
            value = int(str(value).replace(src, dst))

        elif command == "oct":  # [oct]
            value = int(oct(value)[2:])

        elif command == "bksp":  # [bksp]
            value //= 10

        else:
            raise ValueError(f"Commande non gérée : {button!r}")

    return value


def reachable_numbers(buttons, max_presses=3, initial_value=0):
    reached = {initial_value}
    for presses in range(1, max_presses + 1):
        for seq in product(buttons, repeat=presses):
            reached.add(process_buttons(seq, initial_value=initial_value))
    return reached


if __name__ == "__main__":
    test_buttons = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    test_reached = reachable_numbers(test_buttons, max_presses=3)
    print("Test sum:", sum(test_reached))  # 4268

    with open("./AOC-2026/Python/day-05/input.txt", "r", encoding="utf-8") as f:
        input_buttons = f.read().strip().split()

    input_reached = reachable_numbers(input_buttons, max_presses=3)
    print("Input sum:", sum(input_reached))