import Maze
import time

#TODO: Lisää risteyksiä liian usein.

class Vector2:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __str__(self):
        return "(" + str(self.x) + "," + str(self.y) + ")"
    
    def Distance(self,other) -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)

    def Direction(self,other) -> int: #Other must be right next to this
        holder = Vector2(other.x - self.x, other.y - self.y)
        if holder.x == 1:
            return 0
        if holder.y == 1:
            return 1
        if holder.x == -1:
            return 2
        if holder.y == -1:
            return 3
        print("Error at Vector2:Direction!")
        input()
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

def CheckEmptyDirections(curPos:Vector2, previousSteps:list[Vector2], curDir = None) -> list[int]: #Returns a list of empty directions
    dirs = []
    for i in range(4): #Four directions
        if curDir != None and i == (curDir + 2) % 4: #Skipping the direction we came from
            continue
        match Maze.look(i):
            case 0: #Empty tile
                add = True
                for k in range(len(previousSteps)): #Checkking that wasn't previously stepped on.
                    if DirectionToCoordinate(curPos,i) == previousSteps[k]: #Can't step to a previously stepped tile
                        add = False
                        break
                if add:
                    dirs.append(i)

            case 2: #Returns the goal, if it is found
                return [i]
    return dirs

def DirectionToCoordinate(pos:Vector2,d:int) -> Vector2:
    x = pos.x
    y = pos.y
    match d:
        case 0:
            x += 1
        case 1:
            y += 1
        case 2:
            x -= 1
        case 3:
            y -= 1
        case _:
            print("Error at DirectionToCoordinate")
            input()
    return Vector2(x,y)

def PrintVecArr(arr:list[Vector2]):
    for i in range(len(arr)):
        print(arr[i])

def Aarni():
    speed = .1
    intersections = []
    walkedPositions = []
    currentPosition = Vector2(0,0)
    currentDirection = -1


    dirs = CheckEmptyDirections(currentPosition,walkedPositions)
    for i in range(1,len(dirs)):
        intersections.append(DirectionToCoordinate(currentPosition,dirs[i]))

    currentDirection = dirs[0]
    while True:
        time.sleep(speed)          

        walkedPositions.append(Vector2(currentPosition.x,currentPosition.y))
        if Maze.look(currentDirection) == 2:
            return
        Maze.move(currentDirection,True)
        currentPosition = DirectionToCoordinate(currentPosition,currentDirection)

        dirs = CheckEmptyDirections(currentPosition,walkedPositions,currentDirection)
        if ((currentDirection + 1) % 4) in dirs: #Following left wall
            currentDirection = (currentDirection + 1) % 4
            dirs.remove(currentDirection)
            for i in range(len(dirs)):
                intersections.append(DirectionToCoordinate(currentPosition,dirs[i]))
            continue   
        elif len(dirs) == 0: #Returning back on a dead end.
            if len(intersections) == 0:
                return
            time.sleep(speed) 
            while currentPosition.Distance(intersections[-1]) > 1:
                currentDirection = currentPosition.Direction(walkedPositions[-1])
                print(currentPosition,currentDirection,walkedPositions[-1])
                Maze.move(currentDirection,True)
                currentPosition = Vector2(walkedPositions[-1].x,walkedPositions[-1].y)
                time.sleep(speed)
                walkedPositions.pop()
            currentDirection = (currentPosition.Direction(intersections[-1]))
            Maze.move(currentDirection,True)
            currentPosition = Vector2(intersections[-1].x,intersections[-1].y)
            time.sleep(speed) 
            intersections.pop()
            continue

        elif currentDirection in dirs:
            dirs.remove(currentDirection)
            for i in range(len(dirs)):
                intersections.append(DirectionToCoordinate(currentPosition,dirs[i]))
            continue

        elif len(dirs) > 0:
            currentDirection = dirs[0]
            dirs.remove(currentDirection)
            for i in range(len(dirs)):
                intersections.append(DirectionToCoordinate(currentPosition,dirs[i]))
            continue

if __name__ == "__main__":
    indexes = Maze.EmptyPositions()
    Maze.Setup(22,Maze.width * 17 + 17)
    Aarni()
    Maze.printData()