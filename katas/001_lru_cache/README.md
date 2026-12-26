# LRU Cache (O(1) Get & Put)

## Problem Özeti
En Son Kullanılan (Least Recently Used - LRU) önbellek (cache) mekanizmasını tasarlamak. Belirtilen kapasite sınırına ulaşıldığında, en uzun süre boyunca kullanılmamış olan veriyi (key-value çiftini) bellekten atmak (evict) gerekir.

`get(key)` ve `put(key, value)` işlemlerinin her ikisi de kesinlikle **O(1)** zaman karmaşıklığında çalışmalıdır.

## Yaklaşım
O(1) karmaşıklığını elde etmek için iki veri yapısı birleştirilmiştir:
1. **Hash Map (Dict):** Anahtarları (keys) doğrudan bağlı listedeki düğümlere (nodes) O(1) sürede eşler.
2. **Çift Yönlü Bağlı Liste (Doubly Linked List):** Erişim sırasını tutar. Yeni eklenen veya erişilen düğümler listenin başına (head sonrasına) taşınır. Kapasite aşımında ise listenin sonundaki (tail öncesindeki) düğüm silinir.

## Big-O Karmaşıklığı
- **Zaman Karmaşıklığı:** `get()` ve `put()` işlemleri için **O(1)**.
- **Alan (Bellek) Karmaşıklığı:** Kapasite (`capacity`) boyutunda **O(N)**.

## Kullanım Örneği
```python
from solution import LRUCache

cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))  # Çıktı: 1
cache.put(3, 3)      # 2'yi siler
print(cache.get(2))  # Çıktı: -1 (bulunamadı)
```
