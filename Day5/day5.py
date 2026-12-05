from enum import Enum


def readInput(filename):
    buttons:list[MicrowaveAction] = []
    with open(filename, "r") as fp:
        for line in fp:
            btns = line.strip().split(" ")
            for b in btns:
                b = b[1:-1]

                if b[0] == "*":
                    buttons.append(MicrowaveOperation(MicrowaveAction.MP, b[1:]))
                elif b[0] == "/":
                    buttons.append(MicrowaveOperation(MicrowaveAction.DIV, b[1:]))
                elif b == "oct":
                    buttons.append(MicrowaveOperation(MicrowaveAction.OCT))
                elif b == "bksp":
                    buttons.append(MicrowaveOperation(MicrowaveAction.BKSP))
                else:
                    f = b.find("->")
                    if f != -1:
                        buttons.append(MicrowaveOperation(MicrowaveAction.REPLACE, b[:f], b[f+2:]))
                    else:
                        buttons.append(MicrowaveOperation(MicrowaveAction.A, b))


                    

    return buttons


class MicrowaveAction(Enum):
    A=1
    MP=2
    DIV=3
    REPLACE=4
    OCT=5
    BKSP=6

class MicrowaveOperation():
    operand1 = 0
    action:MicrowaveAction = None
    operand2 = None

    def __init__(self, action: MicrowaveAction, operand1=None, operand2=None):
        self.action = action
        self.operand1 = operand1
        self.operand2 = operand2

    def __str__(self):
        return f"{self.action} {self.operand1} {self.operand2}"

class Microvawe():
    operations: list[MicrowaveOperation] = None
    state: str = "0"
    DISPLAY_LIMIT = -1

    def __init__(self, operations: list[MicrowaveOperation], displayLimit=-1):
        self.operations = operations
        self.state = "0"
        self.DISPLAY_LIMIT = displayLimit

    def doOperation(self, operation: MicrowaveOperation):
        newState = ""
        match operation.action:
            case MicrowaveAction.A:
                if self.state == "0":
                    newState = operation.operand1
                else:
                    newState = self.state + operation.operand1
            case MicrowaveAction.MP:
                newState = str(int(self.state) * int(operation.operand1))
            case MicrowaveAction.DIV:
                newState = str(int(int(self.state) / int(operation.operand1)))
            case MicrowaveAction.REPLACE:
                newState = self.state.replace(operation.operand1, operation.operand2)
            case MicrowaveAction.OCT:
                newState = str(oct(int(self.state))).replace("0o", "")
            case MicrowaveAction.BKSP:
                if len(self.state) > 1: 
                    newState = self.state[:-1]
                else:
                    newState = "0"

        if self.DISPLAY_LIMIT == -1 or len(newState) <= self.DISPLAY_LIMIT:
            self.state = newState



endStates = []
def tryOperations(m: Microvawe, depth: int):
    if depth == 3:
        s = int(m.state)
        if s not in endStates:
            endStates.append(s)
        return

    state = m.state
    for op in m.operations:
        m.doOperation(op)
        tryOperations(m, depth+1)
        m.state = state

def tryOperationsInf(m: Microvawe):
    q = [m]
    while len(q) > 0:
        e = q.pop()
        if int(e.state) in endStates:
            continue
        endStates.append(int(e.state))
        for op in m.operations:
            newM = Microvawe(m.operations, m.DISPLAY_LIMIT)
            newM.state = e.state
            newM.doOperation(op)
            q.append(newM)


def part1(operations):
    global endStates
    m = Microvawe(operations)
    endStates = []
    tryOperations(m, 0)
    endStates.sort()
    print(sum(endStates))



def part2(operations):
    global endStates
    m = Microvawe(operations, 4)
    endStates = []
    tryOperationsInf(m)
    endStates.sort()
    print(sum(endStates))



input = readInput("Day5/input.txt")

part1(input)
part2(input)