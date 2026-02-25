#maze.py

#from graphics import Line
from cell import Cell
import time
import random


class Maze():
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win=None, seed=None):
        if seed != None:
            random.seed(seed)
        self.__x1 =x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        self.__create_cells()
        self.visited = False
        
        if self.__num_rows > 0 and self.__num_cols > 0:
            self.__break_entrance_and_exit()
            self.__break_walls_r(0, 0)
            self.__reset_cells_visited()

    def __create_cells(self):
        for i in range(self.__num_cols):
            column = []
            for j in range(self.__num_rows):
                column.append(Cell(self.__win))
            self.__cells.append(column)     
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)
        

    def __draw_cell(self, i, j):
        if self.__win is None:  #boots keeps having me move this back and forth
            return
        x1 = self.__x1+(i * self.__cell_size_x)
        y1 = self.__y1+(j * self.__cell_size_y)
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y
        cell = self.__cells[i][j]
        cell.draw(x1, y1, x2, y2)
        self.__animate()
                                # move the return here next time boots demands i move it

    def __animate(self):
        if self.__win is None:
            return
        self.__win.redraw()
        time.sleep(0.001)

    def __break_entrance_and_exit(self):
        if self.__num_cols == 0 or self.__num_rows == 0:
            return
        entrance_cell = self.__cells[0][0]
        entrance_cell.has_top_wall = False
        self.__draw_cell(0, 0)
        exit_cell = self.__cells[-1][-1]
        exit_cell.has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited=True
        while True:  
            to_visit = []
            if i < self.__num_cols - 1:
                if self.__cells[i + 1][j].visited == False:
                    to_visit.append((i+1, j))
            if i > 0:
                if self.__cells[i - 1][j].visited == False:
                    to_visit.append((i-1, j))
            if j < self.__num_rows - 1:
                if self.__cells[i][j + 1].visited == False:
                    to_visit.append((i, j+1))
            if j > 0:
                if self.__cells[i][j-1].visited == False:
                    to_visit.append((i, j-1))
            if len(to_visit) == 0:
                self.__draw_cell(i, j)
                return
            direction_index = random.randrange(len(to_visit))
            next_index = to_visit[direction_index]

            if next_index[0] == i + 1:
                self.__cells[i][j].has_right_wall = False
                self.__cells[i + 1][j].has_left_wall = False
            if next_index[0] == i - 1:
                self.__cells[i][j].has_left_wall = False
                self.__cells[i - 1][j].has_right_wall = False
            if next_index[1] == j + 1:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[i][j + 1].has_top_wall = False
            if next_index[1] == j - 1:
                self.__cells[i][j].has_top_wall = False
                self.__cells[i][j - 1].has_bottom_wall = False

            self.__break_walls_r(next_index[0], next_index[1])

    def __reset_cells_visited(self):
        for col in self.__cells:
            for cell in col:
                cell.visited = False

    def solve(self):
        return self._solve_r(0, 0)

    def _solve_r(self, i , j):
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        
        # Check left
        if (
            i > 0 
            and not self.__cells[i][j].has_left_wall 
            and not self.__cells[i - 1][j].visited
            ):
            self.__cells[i][j].draw_move(self.__cells[i - 1][j])
            if self._solve_r(i - 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i - 1][j], True)

        # Check right
        if (
            i < self.__num_cols - 1 
            and not self.__cells[i][j].has_right_wall 
            and not self.__cells[i + 1][j].visited
            ):
            self.__cells[i][j].draw_move(self.__cells[i + 1][j])
            if self._solve_r(i + 1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i + 1][j], True)

        # Check top
        if (
            j > 0
            and not self.__cells[i][j].has_top_wall
            and not self.__cells[i][j - 1].visited
            ):
            self.__cells[i][j].draw_move(self.__cells[i][j - 1])
            if self._solve_r(i, j - 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j - 1], True)

        # Check bot
        if (
            j < self.__num_rows - 1
            and not self.__cells[i][j].has_bottom_wall
            and not self.__cells[i][j + 1].visited
            ):
            self.__cells[i][j].draw_move(self.__cells[i][j + 1])
            if self._solve_r(i, j + 1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j + 1], True)
        
        return False