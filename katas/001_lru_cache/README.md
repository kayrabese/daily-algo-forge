# LRU Cache (O(1) Get & Put)

## Problem Özeti
Bu kata, sabit bir kapasiteye sahip ve en az kullanılan öğeyi (Least Recently Used - LRU) otomatik olarak bularak çıkaran bir **LRU Cache** veri yapısının gerçekleştirilmesini kapsar.

## Yaklaşım
O(1) zaman karmaşıklığını garantilemek için iki temel veri yapısı bir arada kullanılır:
1. **Hash Map (Dictionary):** Anahtarları (key) çift yönlü bağlı listenin düğümlerine (Node) O(1) sürede eşler.
2. **Çift Yönlü Bağlı Liste (Doubly Linked List):** Erişim sırasını tutar. Listenin başı (head) en son kullanılanı, sonu (tail) ise en az kullanılanı temsil eder.

## Big-O Karmaşıklığı
- **Zaman Karmaşıklığı:** `get()` ve `put()` operasyonlarının ikisi de $O(1)$ sürede çalışır.
- **Bellek (Space) Karmaşıklığı:** $O(capacity)$, kapasite sınırı kadar düğüm ve hash map kaydı tutulur.

## Kullanım Örneği
```python
from solution import LRUCache

cache = LRUCache(2)
cache.put(1, "A")
cache.put(2, "B")
print(cache.get(1))  # Çıktı: "A"
cache.put(3, "C")    # Kapasite dolduğu için anahtar 2 (LRU) silinir
print(cache.get(2))  # Çıktı: -1 (Bulunamadı)
```
