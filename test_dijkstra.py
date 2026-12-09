import unittest
from src.dijkstra import dijkstra, reconstruct_path, campus_graph


class TestDijkstra(unittest.TestCase):
    def test_expected_distances(self):
        distances, previous, _ = dijkstra(campus_graph(), "A")
        self.assertEqual(
            [distances[n] for n in "ABCDEFGH"],
            [0, 3, 2, 8, 10, 13, 14, 16]
        )
        self.assertEqual(reconstruct_path(previous, "H"),
                         ["A", "C", "B", "D", "E", "F", "G", "H"])

    def test_unreachable_node(self):
        graph = {"A": {"B": 2}, "B": {"A": 2}, "C": {}}
        distances, previous, _ = dijkstra(graph, "A")
        self.assertEqual(distances["C"], float("inf"))
        self.assertEqual(reconstruct_path(previous, "C"), [])

    def test_negative_weight_rejected(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": {"B": -1}, "B": {}}, "A")

    def test_unknown_start_rejected(self):
        with self.assertRaises(ValueError):
            dijkstra({"A": {}}, "Z")


if __name__ == "__main__":
    unittest.main()
