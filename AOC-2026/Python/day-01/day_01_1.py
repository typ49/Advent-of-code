def three_most_iterations(list):
    lib = {}
    for i in list :
        # print(i)
        if (i in lib) : 
            lib.update({i:lib[i]+1})
            # print(lib)
        else : 
            lib.update({i:1})
            # print(lib)
    
    # return the three most common elements
    lib = dict(sorted(lib.items(), key=lambda item: item[1], reverse=True)[:3])
    
    print(lib)
    return lib

def day01_1(textfile):
    list = []
    with open(textfile, "r") as f:
        for line in f:
            list.append(int(line))

    lib = three_most_iterations(list)
    # multiply the three most common elements
    res = 1
    for key in lib.keys():
        res *= key
    return res
#-------------------------------------------------------

if __name__ == '__main__':
    test = [1,1,1,1,2,2,2,3,3,4,54,54,54,54,54,54]

    print(three_most_iterations(test))
    print(day01_1("E:/GitHub/Advent-of-code/AOC-2026/day-01/test.txt"))
    print(day01_1("E:/GitHub/Advent-of-code/AOC-2026/day-01/input.txt"))
    