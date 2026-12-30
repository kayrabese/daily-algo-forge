from typing import Dict, List, Set


class TopologicalSorter:
    """Kahn Algoritması kullanarak DAG (Yönlü Döngüsel Olmayan Grafik)
    üzerinde topolojik sıralama yapar ve döngü tespiti sağlar.
    """

    def __init__(self, nodes: List[str], edges: List[tuple[str, str]]) -> None:
        self.nodes: Set[str] = set(nodes)
        self.edges: List[tuple[str, str]] = edges
        self.graph: Dict[str, List[str]] = {node: [] for node in self.nodes}
        self.in_degree: Dict[str, int] = {node: 0 for node in self.nodes}

        self._build_graph()

    def _build_graph(self) -> None:
        for u, v in self.edges:
            if u in self.graph and v in self.graph:
                self.graph[u].append(v)
                self.in_degree[v] += 1

    def sort(self) -> List[str]:
        """Graf üzerinde topolojik sıralama yapar.

        Eğer graf döngü içeriyorsa ValueError fırlatır.
        """
        queue: List[str] = [
            node
            for node in sorted(self.nodes)
            if self.in_degree[node] == 0
        ]
        result: List[str] = []

        while queue:
            queue.sort()
            current = queue.pop(0)
            result.append(current)

            for neighbor in sorted(self.graph[current]):
                self.in_degree[neighbor] -= 1
                if self.in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(result) != len(self.nodes):
            raise ValueError(
                "Graf döngü (cycle) içeriyor, topolojik sıralama yapılamaz!"
            )

        return result
