def readInput(filename):
    input = []
    with open(filename, "r") as fp:
        for line in fp:
            s = line.strip().split(" ")
            input.append(s[-1])


    return (input[0], int(input[1]), int(input[2]))

        
def part1(seed, start, length):
    minLenght = start+length

    string = seed

    step = 1
    while len(string) < minLenght:
        substr:str = string[step-1:step-1+step]
        string = string + substr[::-1]
        step += 1

    print(string[start-1:start-1+length])


def part2(seed, start, length):
    start = start + 100000000000000
    minLenght = start+length

    string = seed

    step = 1
    while len(string) < minLenght:
        substr:str = string[step-1:step-1+step]
        string = string + substr[::-1]
        step += 1
        print(len(string), step)

    print(string[start-1:start-1+length])



input = readInput("Day8/input.txt")
part1(input[0], input[1], input[2])
part2(input[0], input[1], input[2])