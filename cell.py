from graphics import Line, Point, Window

class Cell:
    def __init__(self, window=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True

        self.__x1 = -1.0
        self.__x2 = -1.0
        self.__y1 = -1.0
        self.__y2 = -1.0

        self.__win = window
        self.visited = False

    def draw(self, x1, y1, x2, y2):
        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2

        if self.__win is None:
            return

        if self.has_left_wall:
            p1 = Point(x1, y1)
            p2 = Point(x1, y2)
            line = Line(p1, p2)
            self.__win.draw_line(line, "black")
        else:
            p1 = Point(x1, y1)
            p2 = Point(x1, y2)
            line = Line(p1, p2)
            self.__win.draw_line(line, "white")

        if self.has_top_wall:
            p1 = Point(x1, y1)
            p2 = Point(x2, y1)
            line = Line(p1, p2)
            self.__win.draw_line(line, "black")
        else:
            p1 = Point(x1, y1)
            p2 = Point(x2, y1)
            line = Line(p1, p2)
            self.__win.draw_line(line, "white")
        
        if self.has_right_wall:
            p1 = Point(x2, y1)
            p2 = Point(x2, y2)
            line = Line(p1, p2)
            self.__win.draw_line(line, "black")
        else:
            p1 = Point(x2, y1)
            p2 = Point(x2, y2)
            line = Line(p1, p2)
            self.__win.draw_line(line, "white")

        if self.has_bottom_wall:
            p1 = Point(x1, y2)
            p2 = Point(x2, y2)
            line = Line(p1, p2)
            self.__win.draw_line(line, "black")
        else:
            p1 = Point(x1, y2)
            p2 = Point(x2, y2)
            line = Line(p1, p2)
            self.__win.draw_line(line, "white")

    def draw_move(self, to_cell, undo=False):
        self_center_x = (self.__x1 + self.__x2) / 2
        self_center_y = (self.__y1 + self.__y2) / 2

        to_center_x = (to_cell.__x1 + to_cell.__x2) / 2
        to_center_y = (to_cell.__y1 + to_cell.__y2) / 2

        p1 = Point(self_center_x, self_center_y)
        p2 = Point(to_center_x, to_center_y)
        line = Line(p1, p2)

        if undo:
            color = "gray"
        else:
            color = "red"

        if self.__win is None:
            return

        self.__win.draw_line(line, color)
