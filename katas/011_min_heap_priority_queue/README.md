# Sıfırdan Binary Min-Heap (İkili Min-Yığın)

Bu kata, Python'ın `heapq` modülünü kullanmadan tamamen sıfırdan bir `MinHeap` veri yapısı implementasyonu geliştirmeyi amaçlar.

## Problem Özeti

Binary Heap (İkili Yığın), tam ikili ağaç (complete binary tree) yapısına sahip ve yığın özelliğini (heap property) sağlayan bir veri yapısıdır. Min-Heap durumunda, her düğümün değeri çocuklarının değerinden küçük ya da eşittir (yani kök düğüm her zaman en küçük elemandır).

Bu projede dizi (list) tabanlı indeksleme kullanılarak şu operasyonlar gerçekleştirilmiştir:
- `push(item)`: Yeni elemanı sona ekleyip yukarı taşıma (`sift-up`).
- `pop()`: Kök elemanı çıkarıp son elemanı köke taşıyıp aşağı kaydırma (`sift-down`).
- `peek()`: En küçük elemanı (kök) inceleme.

## Yaklaşım

- **Dizi İndeksleme:** 0 tabanlı dizide, `i` indeksli bir düğüm için:
  - Sol çocuk: `2 * i + 1`
  - Sağ çocuk: `2 * i + 2`
  - Ebeveyn: `(i - 1) // 2`
- **Sift-Up:** Yeni eleman dizinin sonuna eklenir ve ebeveyninden küçük olduğu sürece yukarı swap edilir.
- **Sift-Down:** Kök eleman silindiğinde, son eleman köke taşınır ve çocuklarından küçük olanla yer değiştirerek doğru konumuna aşağı kaydırılır.

## Big-O Zaman ve Bellek Karmaşıklığı

- **Zaman Karmaşıklığı:**
  - `push(item)`: $O(\log n)$
  - `pop()`: $O(\log n)$
  - `peek()`: $O(1)$
  - `__len__` / `__bool__`: $O(1)$
- **Bellek Karmaşıklığı:** $O(n)$ (eleman sayısına bağlı olarak dinamik liste boyutu).

## Kullanım Örneği

```python
from solution import MinHeap

heap = MinHeap()
heap.push(10)
heap.push(4)
heap.push(15)

print(heap.peek())  # Çıktı: 4
print(heap.pop())   # Çıktı: 4
print(heap.pop())   # Çıktı: 10
```
