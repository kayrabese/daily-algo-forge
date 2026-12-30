# Kahn Algoritması ile Topolojik Sıralama

## Problem Özeti
Bu kata, Yönlü Döngüsel Olmayan Graflar (DAG - Directed Acyclic Graph) üzerinde **Kahn Algoritması** kullanarak topolojik sıralama yapmayı ve graflardaki döngüleri (cycles) tespit etmeyi amaçlar. Topolojik sıralama, düğümler arasındaki yönlü bağımlılıklara göre doğrusal bir sıra oluşturur (örneğin: ders önkoşulları, paket yönetim sistemleri).

## Yaklaşım
Kahn Algoritması şu adımları izler:
1. Grafın düğümlerinin içeriye gelen kenar sayıları (in-degree) hesaplanır.
2. In-degree değeri `0` olan tüm düğümler bir kuyruğa (queue) eklenir.
3. Kuyruktan çıkarılan düğümler sonuç listesine eklenir ve bu düğümün komşularının in-degree değerleri 1 azaltılır.
4. Yeni in-degree değeri `0` olan düğümler kuyruğa eklenir.
5. Kuyruk boşaldığında sonuç listesinin uzunluğu toplam düğüm sayısına eşit değilse, grafın döngü içerdiği anlaşılır ve hata fırlatılır.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı:** $O(V + E)$ (Burada $V$ düğüm sayısını, $E$ kenar sayısını ifade eder).
- **Bellek Karmaşıklığı:** $O(V + E)$ (Graf yapısı, in-degree sözlüğü ve kuyruk için).

## Kullanım Örneği
```python
from solution import TopologicalSorter

nodes = ["A", "B", "C", "D"]
edges = [("A", "C"), ("B", "C"), ("C", "D")]

sorter = TopologicalSorter(nodes, edges)
print(sorter.sort())  # Örnek çıktı: ['A', 'B', 'C', 'D'] veya ['B', 'A', 'C', 'D']
```
