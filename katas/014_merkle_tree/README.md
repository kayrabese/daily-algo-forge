# Merkle Tree & Veri Bütünlüğü Kanıtı

## Problem Özeti
Bu kata, kriptografik sistemlerde (blockchain, dağıtık veritabanları vb.) veri bütünlüğünü doğrulamak ve kanıtlamak için kullanılan **Merkle Tree** (Merkle Ağacı) veri yapısının sıfırdan implementasyonunu içerir.

### Temel Gereksinimler:
1. Verilen transaction (işlem) listesinden SHA-256 tabanlı bir Merkle Ağacı oluşturulması.
2. Ağacın kök (root) değerinin hesaplanması.
3. Belirli bir verinin ağaca ait olduğunu kanıtlayan **Audit Proof (Üyelik Kanıtı)** üretilmesi.
4. Üretilen kanıtın ve verinin, kök hash kullanılarak doğrulanması.

## Yaklaşım
- Ağaç yapısı, en alttaki yaprak düğümlerinden (leaf nodes) başlayarak ikili (binary) gruplar halinde yukarı doğru hashlenerek inşa edilir.
- Eğer bir seviyedeki düğüm sayısı tek ise, son düğüm kendi kendisiyle ikilenir (Bitcoin standardı).
- Üyelik kanıtı (proof), yapraktan köke doğru çıkarken karşılaşılan kardeş (peer) hash'lerinin yön bilgisiyle birlikte saklanmasıyla elde edilir.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Ağaç İnşası (Construction):** Zaman: $O(N \log N)$ veya $O(N)$ (hash maliyetleri hariç), Bellek: $O(N)$
- **Kanıt Üretimi (Proof Generation):** Zaman: $O(\log N)$, Bellek: $O(\log N)$
- **Kanıt Doğrulama (Proof Verification):** Zaman: $O(\log N)$, Bellek: $O(1)$
*(Burada $N$ yaprak düğüm/işlem sayısıdır.)*

## Kullanım Örneği
```python
from solution import MerkleTree

txs = [b"block_data_1", b"block_data_2", b"block_data_3"]
tree = MerkleTree(txs)

# Kök Hash
root = tree.get_root()

# 1 numaralı indeks için kanıt üret
proof = tree.get_proof(1)

# Kanıtı doğrula
is_valid = MerkleTree.verify_proof(b"block_data_2", proof, root)
print(is_valid)  # True
```
