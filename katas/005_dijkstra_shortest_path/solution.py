import heapq
from typing import Dict, List, Tuple, Optional

class DijkstraGraph:
    def __init__(self) -> None:
        self.adjacency_list: Dict[str, List[Tuple[str, float]]] = {}

    def add_edge(self, u: str, v: str, weight: float) -> None:
        if weight < 0:
            raise ValueError("Kenar agirliklari negatif olamaz.")
        if u not in self.adjacency_list:
            self.adjacency_list[u] = []
        if v not in self.adjacency_list:
            self.adjacency_list[v] = []
        self.adjacency_list[u].append((v, weight))

    def shortest_path(self, start: str, target: str) -> Tuple[float, List[str]]:
        if start not in self.adjacency_list and start != target:
            return float('inf'), []
        if start == target:
            return 0.0, [start]

        distances: Dict[str, float] = {node: float('inf') for node in self.adjacency_list}
        distances[start] = 0.0
        previous: Dict[str, Optional[str]] = {node: None for node in self.adjacency_list}
        
        pq: List[Tuple[float, str]] = [(0.0, start)]

        while pq:
            current_dist, u = heapq.heappop(pq)

            if current_dist > distances.get(u, float('inf')):
                continue

            for v, weight in self.adjacency_list.get(u, []):
                distance = current_dist + weight

                if distance < distances.get(v, float('inf')):
                    distances[v] = distance
                    previous[v] = u
                    heapq.heappush(pq, (distance, v))

        if distances.get(target, float('inf')) == float('inf'):
            return float('inf'), []

        path: List[str] = []
        curr: Optional[str] = target
        while curr is not None:
            path.append(curr)
            curr = previous.get(curr)
        path.reverse()

        return distances[target], path
