import random
import os

mazeArrayOriginal = [
    1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
    1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,1,
    1,0,1,0,1,1,1,0,1,1,1,1,1,1,1,1,1,0,1,0,1,
    1,0,1,0,1,0,0,0,0,0,0,0,1,0,1,0,0,0,1,0,1,
    1,0,1,0,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,0,1,
    1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,
    1,0,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,1,1,0,1,
    1,0,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,1,
    1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,1,1,0,1,0,1,
    1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,1,0,1,
    1,1,1,0,1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,
    1,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,
    1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,0,1,0,1,1,1,
    1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,
    1,0,1,1,1,1,1,0,1,0,1,0,1,1,1,0,1,1,1,0,1,
    1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,
    1,0,1,1,1,0,1,1,1,0,1,1,1,0,1,0,1,1,1,0,1,
    1,0,1,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,1,
    1,0,1,0,1,0,1,0,1,1,1,0,1,0,1,0,1,0,1,0,1,
    1,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,
    1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
]

mazeArray = mazeArrayOriginal[:]

moveCount = 0
lookCount = 0
width = 21
height = int(len(mazeArray) / width)
currentPos = None
startpos = None
goalPos = None

def RandomStart():
    global currentPos, startPos, goalPos, mazeArray
    startPos = -1
    while startPos == -1 or mazeArray[startPos] == 1 or startPos == goalPos:
        startPos = random.randint(0,len(mazeArray) - 1) #Index
    currentPos = startPos

def RandomEnd():
    global startPos, goalPos, mazeArray
    goalPos = -1
    while goalPos == -1 or mazeArray[goalPos] == 1 or startPos == goalPos:
        goalPos = random.randint(0,len(mazeArray) - 1)

def Setup(startIndex = None, endIndex = None):
    global currentPos, startPos, goalPos, mazeArray, mazeArrayOriginal
    mazeArray = mazeArrayOriginal[:] #Clear copy of the board
    
    startPos = None
    currentPos = None
    goalPos = None
    
    if startIndex != None:
        currentPos, startPos = startIndex, startIndex
    else:
        RandomStart()
    if endIndex != None:
        goalPos = endIndex
    else:
        RandomEnd()
    mazeArray[goalPos] = 2

#startPos = 22 #Index
#goalPos = width * 17 + 17

def EmptyPositions() -> list[int]: #Returns the indexes of the empty positions
    global mazeArray
    result = []
    for i in range(len(mazeArray)):
        if mazeArray[i] == 0:
            result.append(i)
    return result

def printData():
    print("Start position:", startPos)
    print("Goal position:", goalPos)
    print("Move count:",moveCount)
    print("Look count:", lookCount)

def printBoard():
    global mazeArray
    mazeArrayCopy = mazeArray[:]
    mazeArrayCopy[currentPos] = 3
    for i in range(len(mazeArrayCopy)):
        
        if mazeArrayCopy[i] == 0:
            print("\x1b[38;2;255;255;255m" + "█" + "\x1b[0m", end="")
        if mazeArrayCopy[i] == 1:
            print("\x1b[38;2;0;0;0m" + "█" + "\x1b[0m", end="")
        elif mazeArrayCopy[i] == 2:
            print("\x1b[38;2;0;255;0m" + str(mazeArrayCopy[i]) + "\x1b[0m", end="")
        elif mazeArrayCopy[i] == 3:
            print("\x1b[38;2;255;0;0m" + "☺" + "\x1b[0m", end="")
        if (i+1) % width == 0:
            print("")

def move(dir:int,drawBoard:bool = False):   #0 = right, 1 up, 2 left, 3 down
    global moveCount
    moveCount += 1
    global currentPos
    match dir:
        case 0:
            if mazeArray[currentPos + 1] == 1:
                print("Cannon't go to right from pos " + str(currentPos))
            else:
                currentPos += 1
        case 1:
            if mazeArray[currentPos - width] == 1:
                print("Cannon't go to up from pos " + str(currentPos))
            else:
                currentPos -= width
        case 2:
            if mazeArray[currentPos - 1] == 1:
                print("Cannon't go to left from pos " + str(currentPos))
            else:
                currentPos -= 1
        case 3:
            if mazeArray[currentPos + width] == 1:
                print("Cannon't go to down from pos " + str(currentPos))
            else:
                currentPos += width
        case _:
            print("Incorrect direction")
    if drawBoard:
        ClearConsole()
        printBoard()

def look(dir:int) -> int: #dir 0 = right, 1 up, 2 left, 3 down; Output 0 = empty, 1 = wall, 2 = goal
    global lookCount
    lookCount += 1
    global currentPos
    match dir:
        case 0:
            return mazeArray[currentPos + 1]
        case 1:
            return mazeArray[currentPos - width]
        case 2:
            return mazeArray[currentPos - 1]
        case 3:
            return mazeArray[currentPos + width]
        case _:
            print("Incorrect direction")

def ClearConsole():
    print("\x1b[0m") #Clears ANSI escape code
    os.system('cls' if os.name=='nt' else 'clear')