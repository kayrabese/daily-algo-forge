# LFU Cache (O(1) Frekans Tabanlı Önbellek)

## Problem Özeti
En Sıklıkla Kullanılan (LFU - Least Frequently Used) önbellek politikası, önbellek dolduğunda en az kullanılan öğeyi tahliye eden bir veri yapısıdır. Eşit kullanım sıklığına sahip öğeler arasında ise En Son Kullanılan (LRU) politikası uygulanır. Temel gereksinim, `get` ve `put` işlemlerinin **O(1)** zaman karmaşıklığında çalışmasıdır.

## Yaklaşım
O(1) karmaşıklığını elde etmek için iki ana veri yapısı ve bir çift yönlü bağlı liste (Doubly Linked List) düğüm yapısı kullanılmıştır:
1. **`cache` (HashMap)**: Anahtarları (key) doğrudan düğümlere (Node) bağlar (`O(1)` arama).
2. **`freq_map` (HashMap)**: Frekans değerlerini (`int`), o frekansa sahip düğümleri içeren çift yönlü bağlı listelere (`DoublyLinkedList`) bağlar.
3. **`min_freq`**: Mevcut önbellekteki en düşük frekans değerini takip eder. Bu sayede tahliye edilecek eleman O(1) sürede bulunur.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı**: `get(key)` -> O(1), `put(key, value)` -> O(1)
- **Bellek (Space) Karmaşıklığı**: O(Capacity) - Önbellek kapasitesi kadar düğüm ve harita alanı saklanır.

## Kullanım Örneği
```python
from solution import LFUCache

cache = LFUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))  # Çıktı: 1
cache.put(3, 3)      # 2 numaralı anahtar tahliye edilir (en az kullanılan)
print(cache.get(2))  # Çıktı: -1 (bulunamadı)
print(cache.get(3))  # Çıktı: 3
```
