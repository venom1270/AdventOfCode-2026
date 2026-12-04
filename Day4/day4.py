from queue import PriorityQueue


def readInput(filename):
    barcodes = []
    with open(filename, "r") as fp:
        for line in fp:
            barcodes.append(line.strip())
    return barcodes

def rec(barcode, instruction, i):

    if check(barcode, instruction, i):
        return len(instruction)

    if i >= len(barcode):
        return 999999999

    if barcode[i] != '?':
        return rec(barcode, instruction+barcode[i], i+1)
    else:
        best = 9999999
        for c in 'roygbv':
            barcode = barcode[0:i] + c + barcode[i+1:]
            r = rec(barcode, instruction, i)
            if r < best:
                best = r
        return best

def solveBarcode(barcode):
    pq = PriorityQueue()

    def extendInstruction(pq, instruction, x):
        # If barcode is '?', then we put all options
        n = len(instruction)
        if x == '?':
            for c in 'roygbv':
                pq.put((n+1, instruction + c))
        else:
            pq.put((n+1, instruction + x))
        
    extendInstruction(pq, '', barcode[0])

    lastI = 0
    while not pq.empty():
        (_, instruction) = pq.get()
        i = len(instruction)
        if i != lastI:
            print(i)
            lastI = i
        # If check is good, this is it!
        if check(barcode, instruction, i):
            return i
        # If not, we need to add a letter to instruction, best next one in barcode,
        extendInstruction(pq, instruction, barcode[i])

    return None
    
    

def check(barcode, instruction, start):
    n = len(barcode)
    m = len(instruction)
    if m == 0:
        return False
    i = start
    j = i+m

    def checkInterval(x, y):
        index = 0
        while x < y:
            if barcode[x] != '?' and barcode[x] != instruction[index]:
                return False
            x += 1
            index += 1
        return True

    while j < n:
        if not checkInterval(i, j):
            return False
        i += m
        j += m

    if i < n:
        if not checkInterval(i, n):
            return False
    return True



def part1(barcodes):
    #print(barcodes)
    #print(check('rgbrgbrgbr', 'rgb', 0))
    #print(check('rrrrrr', 'r', 0))

    s = 0
    for barcode in barcodes:
        s += solveBarcode(barcode)

    print(s)


def part2(barcodes):
    barcode = ''.join(barcodes)
    print(barcode)
    print(solveBarcode(barcode))



input = readInput("Day4/test2.txt")

part1(input)
part2(input)