# Disjoint Set Union (DSU) / Union-Find

## Problem Özeti
Disjoint Set Union (DSU) veya Union-Find veri yapısı, ayrık kümelerin birleştirilmesi ve elemanların aynı kümeye ait olup olmadığının sorgulanması işlemlerini neredeyse sabit zamanda ($O(\alpha(N))$) gerçekleştiren optimize edilmiş bir veri yapısıdır. Bu kata kapsamında, **Path Compression (Yol Sıkıştırma)** ve **Union by Rank (Rütbeye Göre Birleştirme)** optimizasyonları ile birlikte tam bir DSU uygulaması beklenmektedir.

## Yaklaşım
- **Path Compression**: `find` operasyonu sırasında, kök düğüme ulaşana kadar ziyaret edilen tüm düğümler doğrudan kök düğüme bağlanır. Böylece gelecekteki sorgular için ağaç yüksekliği minimuma indirilir.
- **Union by Rank**: `union` operasyonu sırasında, yüksekliği (rank) daha küçük olan ağaç, yüksekliği daha büyük olan ağacın altına bağlanır. Ranklar eşitse, birinin rankı 1 artırılır.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı**: Her bir `find`, `union` ve `connected` operasyonu amorte edilmiş olarak $O(\alpha(N))$ karmaşıklığına sahiptir (burada $\alpha$ Inverse Ackermann fonksiyonudur ve pratik olarak $\le 4$ kabul edilir).
- **Bellek Karmaşıklığı**: $N$ eleman için $O(N)$ ek alan gerektirir.

## Kullanım Örneği
```python
from solution import DisjointSet

dsu = DisjointSet[int]()
dsu.union(1, 2)
dsu.union(2, 3)

print(dsu.connected(1, 3)) # True
print(dsu.connected(1, 4)) # False
print(dsu.component_count) # Elemanlar eklendikce guncel bilesen sayisini verir
```
