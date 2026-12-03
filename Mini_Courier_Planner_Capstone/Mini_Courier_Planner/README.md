# Mini-Courier Planner — DAA Capstone

## Project overview
This Python prototype combines four algorithmic components to simulate a courier planning system:
1. **Sorting:** parcels are ordered by earliest deadline, then higher priority.
2. **Dynamic Programming:** 0/1 Knapsack selects the highest-value combination within vehicle capacity.
3. **Graph algorithms:** Dijkstra finds shortest paths between delivery points.
4. **Approximation:** Nearest-neighbor TSP heuristic selects the closest unvisited delivery point and returns to the depot.

The assignment asks for a prototype integrating sorting, dynamic programming, graph algorithms and approximation techniques. This project follows those phases.

## Requirements
- Python 3.8 or later
- No external Python packages required

## Run
Open a terminal in this folder and execute:

```bash
python main.py
```

The program loads `data/sample_data.json` and prints parcel priorities, selected parcels, delivery route, route distance and component runtime measurements.

## Input format
`data/sample_data.json` contains:
- `depot`: starting/ending point
- `vehicle_capacity`: maximum parcel weight
- `parcels`: each parcel has `id`, `name`, `deadline`, `priority`, `weight`, and `value`
- `edges`: undirected roads represented as `[point1, point2, distance_km]`

You can edit the JSON file to test different datasets. Edge distances must be non-negative.

## Algorithm notes and complexity
| Component | Method | Time complexity | Extra space |
|---|---|---:|---:|
| Parcel sorting | Python comparison sort | O(n log n) | O(n) for sorted result |
| Packing | 0/1 Knapsack DP | O(n × W) | O(n × W) |
| Shortest path | Dijkstra with heap | O((V + E) log V) | O(V + E) |
| Route approximation | Nearest neighbor, running Dijkstra for each next stop | O(V × (V + E) log V) | O(V + E) |

Here, `n` is number of parcels, `W` is integer vehicle capacity, `V` is number of graph vertices and `E` is number of roads. The nearest-neighbor route is a heuristic and is **not guaranteed to be the globally shortest TSP tour**.

## Project structure
```text
Mini_Courier_Planner/
├── main.py
├── data/
│   └── sample_data.json
├── docs/
│   ├── project_report.md
│   ├── sample_output.txt
│   └── runtime_results.csv
└── tests/
    └── test_main.py
```

## Testing
Run:
```bash
python -m unittest discover -s tests -v
```

## Limitations and future improvements
- The sample road network is small and uses undirected, non-negative distances.
- Parcel deadlines are used for prioritization; the prototype does not calculate real-world arrival times.
- The nearest-neighbor method is an approximation. 2-opt improvement, traffic data and time-window constraints could be added later.
- Runtime values are machine-dependent and should be measured again on the computer used for demonstration.
