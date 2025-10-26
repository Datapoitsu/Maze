import random
import time
import Maze

def RandomDir():
    moves = 0
    while True:
        time.sleep(0.1)
        dir = []
        for i in range(4):
            holder = Maze.look(i)
            if holder == 0:
                dir.append(i)
            if holder == 2:
                moves += 1
                Maze.move(i)
                print("You won!")
                print("Moves:",moves)
                return
        Maze.move(random.choice(dir))
        moves += 1
        Maze.ClearConsole()
        Maze.printBoard()

if __name__ == "__main__":
    RandomDir()
    Maze.printData()