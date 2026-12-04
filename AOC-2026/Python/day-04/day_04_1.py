Color = ['r', 'o', 'y', 'g', 'b', 'v']
test1 = 'rgbrgbrgbrg' #length of the pattern is 3
test2 = '?rv' #length of the pattern min is 2
test3 = 'o??v???y' #length of the pattern min is 5
test4 = '??bg?v??' #length of the pattern min is 4
test5 = '??b?????' #length of the pattern min is 1
test6 = '???' #length of the pattern min is 1
test7 = ['rgbrgbrgbrg','?rv', 'o??v???y', '??bg?v??', '??b?????', '???']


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

def sum_of_pattern_lengths(list_of_strings):
    total_length = 0
    for string in list_of_strings:
        temp = find_min_pattern_length(string)
        # print(string)
        total_length += temp
    return total_length



if __name__ == "__main__":
    with open("./AOC-2026/python/day-04/input.txt", "r") as f:
        lines = f.read().splitlines()

        print (sum_of_pattern_lengths(test7))  # Sum of pattern lengths for the test strings
        # print (find_min_pattern_length(test1))  # Expected output: 3
        # print (find_min_pattern_length(test2))  # Expected output: 2
        # print (find_min_pattern_length(test3))  # Expected output: 5
        # print (find_min_pattern_length(test4))  # Expected output: 4
        # print (find_min_pattern_length(test5))  # Expected output: 1
        # print (find_min_pattern_length(test6))  # Expected output: 1
        # print (sum_of_pattern_lengths(lines))  # Sum of pattern lengths for all lines in the input file