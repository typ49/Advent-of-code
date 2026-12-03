from itertools import combinations

def get_coordinates(input):
    coordinates = set()

    for r, line in enumerate(input):
        for c, char in enumerate(line):
            if char == "#":
                coordinates.add((r, c))

    return sorted(coordinates)

def get_squares(coords):
    total = 0
    for (r1, c1), (r2,c2) in combinations(coords, 2):
            if r1 == r2 and (r1 + c2 - c1, c1) in coords and (r2 + c2 - c1, c2) in coords:
                total += 1
    return total

if __name__ == "__main__":
    with open('./AOC-2026/Python/day-03/input.txt') as f:
        data = f.read().splitlines()

    test1 = ['#...#','.....','.....','.....','#...#']
    test2 = ['#.#.#','.....','#.#.#','.....','#.#.#']
    test3 = ['..#..','.....','#...#','.....','..#..']


    coords1 = get_coordinates(test1)
    coords2 = get_coordinates(test2)
    coords3 = get_coordinates(test3)
    coords = get_coordinates(data)

    print('test1 : ',get_squares(coords1))
    print('\ntest2 : ', get_squares(coords2))
    print('\ntest3 : ', get_squares(coords3))
    print('\nresult : ',get_squares(coords))