def readInput(filename):
    grid = list()
    with open(filename, "r") as fp:
        for line in fp:
            l = list()
            for c in line.strip():
                l.append(c)
            grid.append(l)
    return grid

def countSquares(grid, startI, startJ):
    count = 0
    for i in range(1, len(grid)-max(startI, startJ)):
        if grid[startI+i][startJ] == "#" and grid[startI][startJ+i] == "#" and grid[startI+i][startJ+i] == "#":
            count += 1
    return count

def countRotatedSquares(grid, startI, startJ):
    count = 0
    N = len(grid)
    
    for i in range(1, N):
        for offset in range(1, i):
            if startI+i-offset >= N or startI+i-offset < 0 or startJ - offset < 0 or startI+offset >= N or startJ+i-offset >= N or startJ+i-offset < 0 or startI+i >= N or startJ+i-offset*2 >= N or startJ+i-offset*2 < 0:
                continue
            if grid[startI+i-offset][startJ-offset] == "#" and grid[startI+offset][startJ+i-offset] == "#" and grid[startI+i][startJ+i-offset*2] == "#":
                count += 1
    return count

def part1(grid):
    N = len(grid)
    M = len(grid[0])

    count = 0

    # Find next '#'
    for i in range(N):
        for j in range(M):
            if grid[i][j] == "#":
                # Count squares with this '#' as starting point
                count += countSquares(grid, i, j)

    print(count)

def part2(grid):
    N = len(grid)
    M = len(grid[0])

    count = 0

    # Find next '#'
    for i in range(N):
        for j in range(M):
            if grid[i][j] == "#":
                # Count squares with this '#' as starting point
                count += countSquares(grid, i, j) + countRotatedSquares(grid, i, j)

    print(count)

grid = readInput("Day3/input.txt")
part1(grid)
part2(grid)