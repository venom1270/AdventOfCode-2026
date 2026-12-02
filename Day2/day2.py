def readInput(filename):
    numbers = []
    with open(filename, "r") as fp:
        for line in fp:
            return line


def part1():
    input = readInput("Day2/input.txt")

    # roygbv
    charToInt = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    n = len(charToInt)

    currentWaypoint = 0
    distance = 0
    for nextWaypoint in input:
        nw = charToInt[nextWaypoint]
        if nw <= currentWaypoint:
            distance += nw + n - currentWaypoint
        else:
            distance += nw - currentWaypoint
        currentWaypoint = nw

    print(distance)




def part2():
    input = readInput("Day2/input.txt")

    # roygbv
    charToInt = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    N = len(charToInt)

    count = [0, 0, 0, 0, 0, 0]
    for w in input:
        count[charToInt[w]] += 1

    n = len(input)

    currentWaypoint = 0
    distance = 0
    for i in range(n):
        candidateWaypoint = currentWaypoint
        d = N
        while count[candidateWaypoint] <= 0:
            candidateWaypoint -= 1
            d -= 1
            if candidateWaypoint < 0:
                candidateWaypoint = N-1
        count[candidateWaypoint] -= 1
        currentWaypoint = candidateWaypoint
        distance += d

    print(distance)

part1()
part2()