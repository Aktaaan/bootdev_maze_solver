# main.py
# Maze Solver Project
# from Boot.dev
# Feb 23, 2026

from graphics import Window
from cell import Cell
from maze import Maze



def main():
    win = Window(800, 600)
    
    # -------(x, y, column, row, size, size)
    maze = Maze(100, 75, 15, 20, 30, 30, win)

    maze.solve()

    win.wait_for_close()
main()
