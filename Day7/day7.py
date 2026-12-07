
from enum import Enum


class NodeType(Enum):
    AT=1
    FROM=2
    BETWEEN=3

class Node:
    name:str = None
    nodeType:NodeType = None
    coords:tuple[int,int] = None
    p1:str = None
    p2:str = None

    def __init__(self, name:str, nodeType:NodeType, coords:tuple[int,int], p1:str=None, p2:str=None):
        self.name = name
        self.nodeType = nodeType
        self.coords = coords
        self.p1 = p1
        self.p2 = p2

    def __str__(self):
        return f"{self.name} | {self.nodeType} | {self.coords} | {self.p1} | {self.p2}"
        

def readInput(filename):
    input:list[Node] = []
    with open(filename, "r") as fp:
        for line in fp:
            c = line.strip().split(" ")
            node = c[0]
            
            coords = None
            p1 = None
            p2 = None
            if line.find("is at") >= 0:
                cds = c[-1].split(",")
                coords = (int(cds[0]), int(cds[1]))
                nodeType = NodeType.AT
            elif line.find("between") >= 0:
                p1 = c[-3]
                p2 = c[-1]
                nodeType = NodeType.BETWEEN
            else:
                cds = c[2].split(",")
                coords = (int(cds[0]), int(cds[1]))
                p1 = c[-1]
                nodeType = NodeType.FROM

            input.append(Node(node, nodeType, coords, p1, p2))                

    return input

def getNodeValue(n: Node, nodeMap) -> tuple[int,int]:

    coords = None
    match n.nodeType:
        case NodeType.AT:
            return n.coords
        case NodeType.FROM:
            n1 = getNodeValue(nodeMap[n.p1], nodeMap)
            coords = (n1[0]+n.coords[0], n1[1]+n.coords[1])            
        case NodeType.BETWEEN:
            n1 = getNodeValue(nodeMap[n.p1], nodeMap)
            n2 = getNodeValue(nodeMap[n.p2], nodeMap)
            coords = (int((n1[0]+n2[0])/2), int((n1[1]+n2[1])/2))
    n.coords = coords
    return coords

def part12(nodes: list[Node]):
    nodeMap = {}
    for n in nodes:
        nodeMap[n.name] = n

    print(getNodeValue(nodeMap["SHOVEL"], nodeMap))

    print(getNodeValue(nodeMap["QS"], nodeMap))

    # X = RHD is between HR and CGCBFH
    # HMRNCQ
    # HMRNCQ is between RGRW and JSSRBK
    # QS
    # X = QS is +197,-42 from CCQDS=BDJGW
    # .......

    # TODO: kind of reverse algorithm??



        
input = readInput("Day7/input.txt")

part12(input)