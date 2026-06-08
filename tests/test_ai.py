import unittest
from src.entities.predator import Predator
from src.entities.prey import Prey
from src.ai.pathfinding import AStarPathfinding
from src.ai.behavior import PredatorBehavior, PreyBehavior

class TestAI(unittest.TestCase):

    def setUp(self):
        self.predator = Predator()
        self.prey = Prey()
        self.pathfinder = AStarPathfinding()

    def test_predator_pathfinding(self):
        start = (0, 0)
        end = (5, 5)
        path = self.pathfinder.find_path(start, end)
        self.assertIsNotNone(path)
        self.assertGreater(len(path), 0)

    def test_prey_evasive_behavior(self):
        initial_position = self.prey.position
        self.predator.position = (1, 1)
        self.prey.update(self.predator)
        self.assertNotEqual(self.prey.position, initial_position)

    def test_predator_behavior(self):
        initial_position = self.predator.position
        self.prey.position = (5, 5)
        self.predator.update(self.prey)
        self.assertNotEqual(self.predator.position, initial_position)

if __name__ == '__main__':
    unittest.main()