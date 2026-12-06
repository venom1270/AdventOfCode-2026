import numpy as np
import math

def readInput(filename):
    connections = []
    with open(filename, "r") as fp:
        for line in fp:
            c = line.strip().split("-")
            main = int(c[0])
            mainConns = c[1].split(",") 
            conns = [int(x) for x in mainConns]
            connections.append((main, conns))                    

    return connections

def makeGraph(connections):
    g = {}

    def addConn(g, i, j):
        if i in g:
            if j not in g[i]:
                g[i].append(j)
        else:
            g[i] = [j]

    for c in connections:
        for conn in c[1]:
            addConn(g, c[0], conn)
            addConn(g, conn, c[0])

    return g

def untangle(g, startingCorner=0):
    # Find corners, edges and others
    corners = [x for x in g if len(g[x]) == 2]
    edges = [x for x in g if len(g[x]) == 3]
    core = [x for x in g if len(g[x]) == 4]
    maxId = len(g)
    N = int(math.sqrt(maxId))

    used = []

    def addToGrid(grid, i, j, x, used):
        grid[i][j] = x
        used.append(x)

    def findEdge(g, i, edges):
        e = [x for x in edges if i in g[x] and x not in used]
        return e[0]

    def findConnection(g, i, j, core):
        e = [x for x in core if i in g[x] and j in g[x] and x not in used]
        return e[0]

    #### Try building the frame
    grid = np.zeros((N, N))
    # Put first corner
    addToGrid(grid, 0, 0, corners[startingCorner], used)
    # Go along j to fill with edges until end of grid - where you find a corner
    for j in range(1, N-1):
        e = findEdge(g, grid[0][j-1], edges)
        addToGrid(grid, 0, j, e, used)
    # Fill rightmost upper corner and right edge
    addToGrid(grid, 0, N-1, [x for x in corners if grid[0][N-2] in g[x] and x not in used][0], used)
    for i in range(1, N-1):
        e = findEdge(g, grid[i-1][N-1], edges)
        addToGrid(grid, i, N-1, e, used)
    # Fill bottom right corner and bottom edge
    addToGrid(grid, N-1, N-1, [x for x in corners if grid[N-2][N-1] in g[x] and x not in used][0], used)
    for j in range(N-1, 1, -1):
        e = findEdge(g, grid[N-1][j], edges)
        addToGrid(grid, N-1, j-1, e, used)
    # Fill bottom lef corner and left edge
    addToGrid(grid, N-1, 0, [x for x in corners if grid[N-1][1] in g[x] and x not in used][0], used)
    for i in range(N-1, 1, -1):
        e = findEdge(g, grid[i][0], edges)
        addToGrid(grid, i-1, 0, e, used)
    # Fill inner core region
    for i in range(1, N-1):
        for j in range(1, N-1):
            c = findConnection(g, grid[i-1][j], grid[i][j-1], core)
            addToGrid(grid, i, j, c, used)


    return grid



def part1(connections):
    g = makeGraph(connections)
    grid = untangle(g)
    center = int(len(grid) / 2)
    print(int(grid[center][center]))


def part2(connections):
    g = makeGraph(connections)
    # Generate all four possible configurations
    grids = [untangle(g, 0), untangle(g, 1), untangle(g, 2), untangle(g, 3)]

    # Check which one is correct orientation
    distances = [(47-29, 30-59), (47-56, 30-35), (29-56, 59-35)]
    for grid in grids:
        l1 = [(i,j) for i in range(len(grid)) for j in range(len(grid)) if grid[i][j] == 1][0]
        l2 = [(i,j) for i in range(len(grid)) for j in range(len(grid)) if grid[i][j] == 2][0]
        l3 = [(i,j) for i in range(len(grid)) for j in range(len(grid)) if grid[i][j] == 3][0]
        d = [(l1[0]-l2[0], l1[1]-l2[1]), (l1[0]-l3[0], l1[1]-l3[1]), (l2[0]-l3[0], l2[1]-l3[1])]
        if d[0] == distances[0] and d[1] == distances[1] and d[2] == distances[2]:
            # Check for light 2026 - add difference in coordinate shift
            l2026 = [(i,j) for i in range(len(grid)) for j in range(len(grid)) if grid[i][j] == 2026][0]
            diff = (47-l1[0], 30-l1[1])
            print((l2026[0]+diff[0], l2026[1]+diff[1]))
            break
        
input = readInput("Day6/input.txt")

part1(input)
part2(input)