from cell import Cell
from graphics import Window
from maze import Maze


def main() -> None:
    win = Window(800, 600) # Can be modified, only the 800 and 600.

    maze = Maze(50, 50, 11, 15, 50, 50, win) # Can be modified, but not the win.
    maze.solve()

    win.wait_for_close()


main()
