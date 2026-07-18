from graphics import Window
from cell import Cell
import time
import random

class Maze:
    def __init__(self, x1: int, y1: int, num_rows: int, num_cols: int, cell_size_x: float, cell_size_y: float, win: Window=None, seed=None) -> None:
        self.__cells = []
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__create_cells()
        self.__break_entrance_and_exit()
        if seed is not None:
            random.seed(seed)
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()

    def __create_cells(self):
        for i in range(self.__num_cols):
            columns = []
            for j in range(self.__num_rows):
                cell = Cell(self.__win)
                columns.append(cell)
            self.__cells.append(columns)
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j):
        cell_x1 = self.__x1 + (i * self.__cell_size_x)
        cell_y1 = self.__y1 + (j * self.__cell_size_y)
        cell_x2 = cell_x1 + self.__cell_size_x
        cell_y2 = cell_y1 + self.__cell_size_y

        cell = self.__cells[i][j]
        cell.draw(cell_x1, cell_y1, cell_x2, cell_y2)
        self.__animate()

    def __animate(self):
        if self.__win is None:
            return
        self.__win.redraw()
        time.sleep(0.05)

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited = True
        while True:
            to_visit = []

            if i > 0 and not self.__cells[i - 1][j].visited:
                to_visit.append((i - 1, j))

            if i < self.__num_cols - 1 and not self.__cells[i + 1][j].visited:
                to_visit.append((i + 1, j))

            if j > 0 and not self.__cells[i][j - 1].visited:
                to_visit.append((i, j - 1))

            if j < self.__num_rows - 1 and not self.__cells[i][j + 1].visited:
                to_visit.append((i, j + 1))
            
            if len(to_visit) == 0:
                self.__draw_cell(i, j)
                return
            
            next_i, next_j = random.choice(to_visit)

            if next_i == i - 1:
                self.__cells[i][j].has_left_wall = False
                self.__cells[next_i][next_j].has_right_wall = False
        
            elif next_i == i + 1:
                self.__cells[i][j].has_right_wall = False
                self.__cells[next_i][next_j].has_left_wall = False
            
            elif next_j == j - 1:
                self.__cells[i][j].has_top_wall = False
                self.__cells[next_i][next_j].has_bottom_wall = False
            
            elif next_j == j + 1:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[next_i][next_j].has_top_wall = False

            self.__break_walls_r(next_i, next_j)

    def __reset_cells_visited(self):
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__cells[i][j].visited = False

    def _solve_r(self, i, j):
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        # right
        if i < self.__num_cols - 1 and not self.__cells[i + 1][j].visited and not self.__cells[i][j].has_right_wall:
            self.__cells[i][j].draw_move(self.__cells[i + 1][j])
            result = self._solve_r(i + 1, j)
            if result:
                return True
            self.__cells[i][j].draw_move(self.__cells[i + 1][j], undo=True)
        # left
        if i > 0 and not self.__cells[i - 1][j].visited and not self.__cells[i][j].has_left_wall:
            self.__cells[i][j].draw_move(self.__cells[i - 1][j])
            result = self._solve_r(i - 1, j)
            if result:
                return True
            self.__cells[i][j].draw_move(self.__cells[i - 1][j], undo=True)
        # up
        if j > 0 and not self.__cells[i][j - 1].visited and not self.__cells[i][j].has_top_wall:
            self.__cells[i][j].draw_move(self.__cells[i][j - 1])
            result = self._solve_r(i, j - 1)
            if result:
                return True
            self.__cells[i][j].draw_move(self.__cells[i][j - 1], undo=True)
        # down
        if j < self.__num_rows - 1 and not self.__cells[i][j + 1].visited and not self.__cells[i][j].has_bottom_wall:
            self.__cells[i][j].draw_move(self.__cells[i][j + 1])
            result = self._solve_r(i, j + 1)
            if result:
                return True
            self.__cells[i][j].draw_move(self.__cells[i][j + 1], undo=True)
        return False

    def solve(self):
        return self._solve_r(0, 0)
