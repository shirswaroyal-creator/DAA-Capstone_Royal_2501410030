import json
import heapq
import time
from pathlib import Path

def sort_parcels(parcels):
    """Prioritize parcels by earliest deadline, then highest priority."""
    return sorted(parcels, key=lambda p: (p["deadline"], -p["priority"], p["id"]))

def knapsack_parcels(parcels, capacity):
    """0/1 knapsack: maximize total parcel value within vehicle capacity."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, 1):
        weight, value = parcel["weight"], parcel["value"]
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i - 1][cap]
            if weight <= cap:
                dp[i][cap] = max(dp[i][cap], dp[i - 1][cap - weight] + value)

    selected = []
    cap = capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i - 1][cap]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            cap -= parcel["weight"]
    selected.reverse()
    return selected, dp[n][capacity]

def build_graph(edges):
    graph = {}
    for source, target, distance in edges:
        graph.setdefault(source, []).append((target, distance))
        graph.setdefault(target, []).append((source, distance))
    return graph

def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    parents = {node: None for node in graph}
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        current_distance, node = heapq.heappop(queue)
        if current_distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            new_distance = current_distance + weight
            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                parents[neighbor] = node
                heapq.heappush(queue, (new_distance, neighbor))
    return distances, parents

def reconstruct_path(parents, destination):
    path = []
    while destination is not None:
        path.append(destination)
        destination = parents.get(destination)
    return list(reversed(path))

def nearest_neighbor_route(graph, start):
    """Approximate a tour using repeated shortest paths and nearest unvisited node."""
    remaining = set(graph) - {start}
    route = [start]
    total_distance = 0
    current = start
    legs = []
    while remaining:
        distances, parents = dijkstra(graph, current)
        reachable = [(distances.get(node, float("inf")), node) for node in remaining]
        distance, next_node = min(reachable)
        if distance == float("inf"):
            raise ValueError(f"Some delivery points are unreachable from {current}: {sorted(remaining)}")
        path = reconstruct_path(parents, next_node)
        legs.append({"from": current, "to": next_node, "path": path, "distance": distance})
        total_distance += distance
        route.append(next_node)
        remaining.remove(next_node)
        current = next_node
    # Return to depot to complete the tour.
    distances, parents = dijkstra(graph, current)
    if start in distances and distances[start] != float("inf"):
        back_path = reconstruct_path(parents, start)
        legs.append({"from": current, "to": start, "path": back_path, "distance": distances[start]})
        total_distance += distances[start]
        route.append(start)
    return route, total_distance, legs

def run_planner(data):
    parcels = sort_parcels(data["parcels"])
    selected, total_value = knapsack_parcels(parcels, data["vehicle_capacity"])
    graph = build_graph(data["edges"])
    route, distance, legs = nearest_neighbor_route(graph, data["depot"])
    return {
        "prioritized_parcels": parcels,
        "selected_parcels": selected,
        "total_packing_value": total_value,
        "vehicle_capacity": data["vehicle_capacity"],
        "used_capacity": sum(p["weight"] for p in selected),
        "route": route,
        "route_distance": distance,
        "route_legs": legs
    }

def benchmark(data):
    """Measure major components; values vary by machine and run."""
    results = {}
    start = time.perf_counter()
    ordered = sort_parcels(data["parcels"])
    results["sorting_seconds"] = time.perf_counter() - start

    start = time.perf_counter()
    knapsack_parcels(ordered, data["vehicle_capacity"])
    results["knapsack_seconds"] = time.perf_counter() - start

    graph = build_graph(data["edges"])
    start = time.perf_counter()
    dijkstra(graph, data["depot"])
    results["dijkstra_seconds"] = time.perf_counter() - start

    start = time.perf_counter()
    nearest_neighbor_route(graph, data["depot"])
    results["nearest_neighbor_tour_seconds"] = time.perf_counter() - start
    return results

def main():
    data_path = Path(__file__).parent / "data" / "sample_data.json"
    with data_path.open(encoding="utf-8") as file:
        data = json.load(file)

    result = run_planner(data)
    print("MINI-COURIER PLANNER")
    print("=" * 55)
    print("\n1. PARCEL PRIORITIZATION")
    for p in result["prioritized_parcels"]:
        print(f'{p["id"]}: {p["name"]} | deadline={p["deadline"]} | priority={p["priority"]}')
    print("\n2. OPTIMAL PACKING PLAN (0/1 KNAPSACK)")
    print(f'Capacity: {result["vehicle_capacity"]} kg')
    print(f'Used: {result["used_capacity"]} kg | Total value: {result["total_packing_value"]}')
    for p in result["selected_parcels"]:
        print(f'- {p["id"]}: {p["name"]} ({p["weight"]} kg, value {p["value"]})')
    print("\n3. DELIVERY ROUTE (NEAREST-NEIGHBOR APPROXIMATION)")
    print(" -> ".join(result["route"]))
    print(f'Total route distance: {result["route_distance"]} km')
    for leg in result["route_legs"]:
        print(f'  {leg["from"]} to {leg["to"]}: {" -> ".join(leg["path"])} ({leg["distance"]} km)')
    print("\n4. RUNTIME MEASUREMENTS")
    for name, seconds in benchmark(data).items():
        print(f"{name}: {seconds:.8f} seconds")
    print("\nNote: Runtime depends on computer, Python version and input size.")

if __name__ == "__main__":
    main()
