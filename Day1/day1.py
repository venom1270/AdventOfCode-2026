def readInput(filename):
    numbers = []
    with open(filename, "r") as fp:
        for line in fp:
            numbers.append(int(line))
    return numbers


def part1():
    input = readInput("Day1/input.txt")
    things = {}
    for i in input:
        if i in things:
            things[i] += 1
        else:
            things[i] = 1
    #print(things)

    top1, top2, top3 = (-1,-1), (-1,-1), (-1,-1)
    for k, v in things.items():
        if top1[0] == -1:
            top1 = (k, v)
        elif top2[0] == -1:
            if top1[1] < v:
                top2 = top1
                top1 = (k, v)
            else:
                top2 = (k, v)
        elif top3[0] == -1:
            if top2[1] < v:
                if top1[1] < v:
                    top3 = top2
                    top2 = top1
                    top1 = (k, v)
                else:
                    top3 = top2
                    top2 = (k, v)
            else:
                top3 = (k, v)
        else:
            if top3[1] < v:
                if top2[1] < v:
                    if top1[1] < v:
                        top3 = top2
                        top2 = top1
                        top1 = (k, v)
                    else:
                        top3 = top2
                        top2 = (k, v)
                else:
                    top3 = (k, v)
            else:
                continue 
            
    #print(top1, top2, top3)
    print("Part 1 result: ", top1[0]*top2[0]*top3[0])


def part2():
    input = readInput("Day1/input.txt")
    things = {}
    for i in input:
        if i in things:
            things[i] += 1
        else:
            things[i] = 1
    #print(things)

    top1, top2, top3 = (-1,-1), (-1,-1), (-1,-1)
    for k, v in things.items():
        if top1[0] == -1:
            top1 = (k, v)
        elif top2[0] == -1:
            if top1[1] > v:
                top2 = top1
                top1 = (k, v)
            else:
                top2 = (k, v)
        elif top3[0] == -1:
            if top2[1] > v:
                if top1[1] > v:
                    top3 = top2
                    top2 = top1
                    top1 = (k, v)
                else:
                    top3 = top2
                    top2 = (k, v)
            else:
                top3 = (k, v)
        else:
            if top3[1] > v:
                if top2[1] > v:
                    if top1[1] > v:
                        top3 = top2
                        top2 = top1
                        top1 = (k, v)
                    else:
                        top3 = top2
                        top2 = (k, v)
                else:
                    top3 = (k, v)
            else:
                continue 
            
    #print(top1, top2, top3)
    print("Part 2 result: ", top1[0]*top2[0]*top3[0])


part1()
part2()