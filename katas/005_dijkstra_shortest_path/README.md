# Dijkstra En Kısa Yol Algoritması

## Problem Özeti
Bu kata, ağırlıklı yönlü graflarda (weighted directed graphs) başlangıç düğümünden hedef düğüme olan en kısa mesafeyi bulmayı ve bu rotayı (path reconstruction) yeniden oluşturmayı amaçlar. Çözüm, standart kütüphanede yer alan `heapq` modülü ile min-heap veri yapısını kullanmalıdır.

## Yaklaşım
- Graf, komşuluk listesi (adjacency list) olarak tutulur.
- `heapq` kullanılarak öncelik kuyruğu (priority queue) oluşturulur. Her adımda en küçük mesafeye sahip düğüm işlenir.
- Negatif kenar ağırlıkları durumunda `ValueError` fırlatılır.
- Rota rekonstrüksiyonu için her düğümün ebeveyn (previous) takibi yapılır.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı:** $O((V + E) \log V)$, burada $V$ düğüm (vertex) sayısını, $E$ ise kenar (edge) sayısını ifade eder.
- **Bellek Karmaşıklığı:** $O(V + E)$, grafın saklanması ve kuyruk/mesafe haritaları için gereklidir.

## Kullanım Örneği
```python
from solution import DijkstraGraph

g = DijkstraGraph()
g.add_edge('A', 'B', 4.0)
g.add_edge('A', 'C', 2.0)
g.add_edge('C', 'B', 1.0)

dist, path = g.shortest_path('A', 'B')
print(dist)  # 3.0
print(path)  # ['A', 'C', 'B']
```
