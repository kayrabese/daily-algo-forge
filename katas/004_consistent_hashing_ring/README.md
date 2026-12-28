# Consistent Hashing Ring (Tutarlı Özetleme Halkası)

## Problem Özeti
Dağıtık sistemlerde anahtarların (keys) sunuculara (nodes) dengeli ve esnek bir şekilde dağıtılması gerekir. Sunucu ekleme veya çıkarma durumlarında minimum anahtarın yeniden etiketlenmesini (remapping) sağlamak için **Consistent Hashing** algoritması kullanılır. Halka yapısındaki dengesizlikleri önlemek için ise **Virtual Nodes (sanal düğümler)** mekanizması uygulanmıştır.

## Yaklaşım
- **MD5 Hash Fonksiyonu:** Anahtarları ve sanal düğüm tanımlayıcılarını 128-bitlik tamsayılara dönüştürmek için kullanılır.
- **Sanal Düğümler:** Her fiziksel düğüm, `replicas` sayısı kadar sanal kopyayla halka (ring) üzerine yerleştirilir, böylece yük dağılımı homojenleşir.
- **İkili Arama (Binary Search):** `bisect` modülü kullanılarak O(log N) karmaşıklığında anahtara karşılık gelen düğüm hızlıca bulunur.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Düğüm Ekleme (`add_node`):** Zaman: $O(R \log N)$ (Burada $R$ sanal düğüm sayısı, $N$ toplam halka boyutu), Bellek: $O(R)$.
- **Düğüm Kaldırma (`remove_node`):** Zaman: $O(R \log N)$.
- **Anahtar Sorgulama (`get_node`):** Zaman: $O(\log N)$, Bellek: $O(1)$.
- **Genel Alan Karmaşıklığı:** $O(N \times R)$ (Tüm sanal düğümler için).

## Kullanım Örneği
```python
from solution import ConsistentHashingRing

ring = ConsistentHashingRing(replicas=100)
ring.add_node("CacheServer-1")
ring.add_node("CacheServer-2")

assigned_node = ring.get_node("user_session_12345")
print(f"Key assigned to: {assigned_node}")
```
