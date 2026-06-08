import unittest
from src.grid import Grid

class TestGrid(unittest.TestCase):

    def setUp(self):
        self.grid = Grid(width=10, height=10)

    def test_obstacle_generation(self):
        self.grid.generate_obstacles(5)
        obstacle_count = sum(1 for row in self.grid.grid for cell in row if cell == 1)
        self.assertEqual(obstacle_count, 5)

    def test_valid_path(self):
        self.grid.generate_obstacles(5)
        start = (0, 0)
        end = (9, 9)
        self.assertTrue(self.grid.is_path_valid(start, end))

    def test_invalid_path(self):
        self.grid.generate_obstacles(100)  # Fill the grid with obstacles
        start = (0, 0)
        end = (9, 9)
        self.assertFalse(self.grid.is_path_valid(start, end))

    def test_grid_initialization(self):
        self.assertEqual(len(self.grid.grid), 10)
        self.assertEqual(len(self.grid.grid[0]), 10)

if __name__ == '__main__':
    unittest.main()