# Mini-Courier Planner — Project Report

## 1. Introduction
The Mini-Courier Planner is a Python-based prototype for planning parcel packing and delivery routes. It combines the algorithms covered in the Design & Analysis of Algorithms course: sorting, dynamic programming, shortest-path graph processing and an approximation technique.

## 2. Problem statement
Given a list of parcels, a vehicle capacity and a road graph, the system prioritizes parcels, chooses a valuable set that fits the vehicle and creates an ordered route through the delivery points.

## 3. Objectives
- Prioritize parcels using deadline and priority.
- Select parcels without exceeding vehicle capacity.
- Calculate shortest paths between locations.
- Create an approximate delivery tour.
- Record runtime of the major algorithmic steps.

## 4. Algorithm design
### Phase 1 — Courier Problem Design and Planning
Each parcel stores an identifier, name, deadline, priority, weight and value. The road network is an undirected weighted graph. The depot is the starting point and the final return point.

### Phase 2 — Package Prioritization and Box Filling
Parcels are sorted by ascending deadline, descending priority and identifier. A 0/1 Knapsack dynamic-programming table finds the maximum total parcel value for the given integer capacity. Each parcel is either selected completely or not selected.

### Phase 3 — Route Maker and Graph Processing
Dijkstra's algorithm calculates shortest paths from the current location. The nearest-neighbor heuristic repeatedly visits the closest unvisited delivery point and finally returns to the depot. The heuristic is an approximation, not an exact TSP solver.

### Phase 4 — Performance Testing and Optimization
The application measures sorting, knapsack, Dijkstra and route-planning runtime with `time.perf_counter()`. Measurements vary with hardware and input size. Use additional JSON datasets with increasing numbers of parcels and graph vertices for a fuller performance study.

### Phase 5 — Final Report and Demonstration
Run `python main.py`, explain each printed section, and demonstrate a changed dataset. The test suite checks sorting, packing, shortest paths and route generation.

## 5. Sample data and expected behaviour
The supplied sample contains six parcels, a vehicle capacity of 15 kg, one depot and five delivery points. The program displays the sorted parcel list, selected parcel set, route, total distance and measured runtimes. Exact runtime values depend on the computer.

## 6. Complexity analysis
- Sorting: O(n log n)
- 0/1 Knapsack: O(nW) time and O(nW) space
- Dijkstra with a binary heap: O((V+E) log V)
- Nearest-neighbor route using repeated Dijkstra: O(V(V+E) log V)

## 7. Conclusion
The prototype demonstrates how multiple DAA techniques can be integrated into one practical planning problem. It produces a feasible packing plan and an approximate route. It can be extended with delivery time windows, directed roads, traffic information and route-improvement heuristics.

## 8. Demonstration checklist
- Explain the parcel sorting key.
- Explain how the DP table chooses parcels.
- Trace one Dijkstra shortest-path calculation.
- Explain why nearest neighbor is an approximation.
- Change capacity or a road distance and run again.
- Discuss time and space complexity.
