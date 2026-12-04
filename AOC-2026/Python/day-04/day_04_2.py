Color = ['r', 'o', 'y', 'g', 'b', 'v']
test7 = 'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'



"""
- Rechercher la longueur minimale d'un motif répétitif.
- Exploiter le modulo pour déterminer la position des couleurs.
- Utiliser un dictionnaire pour mémoriser les contraintes.
- Détecter les contradictions et éviter les calculs inutiles.
"""

def find_min_pattern_length(s):
    n = len(s)
    for length in range(1, n + 1):
        valid = True
        constraints = {}
        for i in range(n):
            if s[i] != '?':
                pos = i % length
                if pos in constraints:
                    if constraints[pos] != s[i]:
                        valid = False
                        break
                else:
                    constraints[pos] = s[i]
        if valid:
            return length
    return n  # If no pattern found, the whole string is the pattern



if __name__ == "__main__":
    with open("./AOC-2026/python/day-04/input.txt", "r") as f:
        lines = f.read().splitlines()

        data = ''.join(lines)

        print(data)

        print (find_min_pattern_length(test7))  # Sum of pattern lengths for the test strings
        # print (find_min_pattern_length(test1))  # Expected output: 3
        # print (find_min_pattern_length(test2))  # Expected output: 2
        # print (find_min_pattern_length(test3))  # Expected output: 5
        # print (find_min_pattern_length(test4))  # Expected output: 4
        # print (find_min_pattern_length(test5))  # Expected output: 1
        # print (find_min_pattern_length(test6))  # Expected output: 1
        print (find_min_pattern_length(data))  # Sum of pattern lengths for all lines in the input file