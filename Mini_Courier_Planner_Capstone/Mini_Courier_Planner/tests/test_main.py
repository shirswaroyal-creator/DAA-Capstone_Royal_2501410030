import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import sort_parcels, knapsack_parcels, build_graph, dijkstra, nearest_neighbor_route

class PlannerTests(unittest.TestCase):
    def test_sorting(self):
        parcels = [
            {"id":"B","deadline":2,"priority":1},
            {"id":"A","deadline":1,"priority":2},
            {"id":"C","deadline":1,"priority":4}
        ]
        self.assertEqual([p["id"] for p in sort_parcels(parcels)], ["C","A","B"])

    def test_knapsack(self):
        parcels = [
            {"id":"A","weight":2,"value":30},
            {"id":"B","weight":3,"value":50},
            {"id":"C","weight":4,"value":60}
        ]
        chosen, value = knapsack_parcels(parcels, 5)
        self.assertEqual(value, 80)
        self.assertEqual(sum(p["weight"] for p in chosen), 5)

    def test_dijkstra(self):
        graph = build_graph([("X","Y",2),("Y","Z",3),("X","Z",9)])
        distances, _ = dijkstra(graph, "X")
        self.assertEqual(distances["Z"], 5)

    def test_route(self):
        graph = build_graph([("Depot","A",2),("A","B",3),("Depot","B",8)])
        route, distance, _ = nearest_neighbor_route(graph, "Depot")
        self.assertEqual(route[0], "Depot")
        self.assertEqual(route[-1], "Depot")
        self.assertGreater(distance, 0)

if __name__ == "__main__":
    unittest.main()
