import unittest
from maze import Maze

class Tests(unittest.TestCase):
    def test_maze_reset_cells_visited(self):
        num_cols = 8
        num_rows = 8
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        for i in range(num_cols):
            for j in range(num_rows):
                self.assertFalse(
                    m1._Maze__cells[i][j].visited
                )
                
if __name__ == "__main__":
    unittest.main()
