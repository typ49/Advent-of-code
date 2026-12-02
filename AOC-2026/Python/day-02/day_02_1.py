# on a un pattern de 6 lettres (roygbv) qui se répète à l'infini.
# on a un programme qui donne les point de passage d'un robot (les 6 même lettres dans un ordre donnée d'une longueur n)
# on doit trouver la distance parcourue par le robot en suivant le programme sur le pattern infini.

test1 = "obbvb"     # distance : 16
test2 = "roygbv"    # distance : 11
test3 = "vbgyor"    # distance : 30
test4 = "vvvvvv"    # distance : 35


if __name__ == "__main__":
    with open("./AOC-2026/Python/day-02/input.txt", "r") as f:
        data = f.read().strip()

    def get_distance(data: str) -> int:
        current = 0
        distance = 0

        for next in map("roygbv".index, data):
            distance += (next - current) % 6 or 6
            current = next

        return distance

    print("Distance for test1:", get_distance(test1))  # 16
    print("Distance for test2:", get_distance(test2))  # 11
    print("Distance for test3:", get_distance(test3))  # 30
    print("Distance for test4:", get_distance(test4))  # 35
    print("Distance for data:", get_distance(data))